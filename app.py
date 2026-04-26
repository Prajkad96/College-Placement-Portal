from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from mysql.connector import Error
import os
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'sspmcoe_placement_secret_2024'

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# ── DB ────────────────────────────────────────────────────────────────────────

def get_db():
    try:
        return mysql.connector.connect(
            host='localhost', user='root', password='', database='placement'
        )
    except Error as e:
        print(f"DB error: {e}")
        return None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ── Public ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/features')
def features():
    return render_template('features.html')

@app.route('/how_it_works')
def how_it_works():
    return render_template('how_it_works.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# ── Login / Logout ────────────────────────────────────────────────────────────

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user_type = request.form.get('userType', '')
        username  = request.form.get('username', '')
        password  = request.form.get('password', '')

        if not all([user_type, username, password]):
            session['login_error'] = 'Please fill in all fields.'
            return redirect(url_for('login'))

        conn = get_db()
        if not conn:
            session['login_error'] = 'Database connection failed.'
            return redirect(url_for('login'))

        cursor = conn.cursor(dictionary=True)
        table = 'students' if user_type == 'student' else 'tpo'
        cursor.execute(f"SELECT * FROM {table} WHERE email=%s AND password=%s", (username, password))
        user = cursor.fetchone()
        cursor.close(); conn.close()

        if user:
            session['userType'] = user_type
            return redirect(url_for('student_welcome' if user_type == 'student' else 'tpo_welcome'))
        else:
            session['login_error'] = 'Incorrect email or password. Please try again.'
            return redirect(url_for('login'))

    login_error = session.pop('login_error', None)
    return render_template('login.html', login_error=login_error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ── Student Registration ───────────────────────────────────────────────────────

@app.route('/stud_register')
def stud_register():
    return render_template('stud_register.html')

@app.route('/stud_process', methods=['POST'])
def stud_process():
    data = {k: request.form.get(k, '') for k in
            ['first_name','last_name','email','phone','birthdate','password','branch']}
    resume_filename = ''
    if 'resume' in request.files:
        f = request.files['resume']
        if f and f.filename and allowed_file(f.filename):
            resume_filename = secure_filename(f.filename)
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], resume_filename))

    conn = get_db()
    if not conn:
        flash('Database connection failed.', 'error')
        return redirect(url_for('stud_register'))
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO students (first_name,last_name,email,phone,birthdate,password,branch,resume) "
            "VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
            (*data.values(), resume_filename)
        )
        conn.commit(); cur.close(); conn.close()
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    except Error as e:
        flash(f'Error: {e}', 'error')
        return redirect(url_for('stud_register'))

# ── TPO Registration ──────────────────────────────────────────────────────────

@app.route('/tpo_register')
def tpo_register():
    return render_template('tpo_register.html')

@app.route('/tpo_reg_process', methods=['POST'])
def tpo_reg_process():
    data = {k: request.form.get(k,'') for k in
            ['first_name','last_name','email','phone','password']}
    conn = get_db()
    if not conn:
        flash('Database connection failed.', 'error')
        return redirect(url_for('tpo_register'))
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tpo (first_name,last_name,email,phone,password) VALUES (%s,%s,%s,%s,%s)",
            tuple(data.values())
        )
        conn.commit(); cur.close(); conn.close()
        flash('TPO registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    except Error as e:
        flash(f'Error: {e}', 'error')
        return redirect(url_for('tpo_register'))

# ── Student Dashboard ─────────────────────────────────────────────────────────

@app.route('/student_welcome')
def student_welcome():
    if session.get('userType') != 'student':
        return redirect(url_for('login'))
    conn = get_db()
    jobs = []
    if conn:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM job_postings ORDER BY posted_date DESC")
        jobs = cur.fetchall(); cur.close(); conn.close()
    return render_template('student_welcome.html', job_postings=jobs)

@app.route('/apply_job')
def apply_job():
    if session.get('userType') != 'student':
        return render_template('apply_job.html', error='You are not logged in as a student.')
    job_id = request.args.get('job_id')
    if not job_id:
        return render_template('apply_job.html', error='Job ID not specified.')
    return render_template('apply_job.html', success='Your job application has been submitted successfully!')

# ── TPO Dashboard ─────────────────────────────────────────────────────────────

@app.route('/tpo_welcome')
def tpo_welcome():
    if session.get('userType') != 'tpo':
        return redirect(url_for('login'))
    conn = get_db()
    jobs = []
    if conn:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM job_postings ORDER BY posted_date DESC")
        jobs = cur.fetchall(); cur.close(); conn.close()
    return render_template('tpo_welcome.html', job_postings=jobs)

# ── Job CRUD ──────────────────────────────────────────────────────────────────

@app.route('/add_job_posting')
def add_job_posting():
    if session.get('userType') != 'tpo':
        return redirect(url_for('login'))
    return render_template('add_job_posting.html')

@app.route('/add_job', methods=['POST'])
def add_job():
    if session.get('userType') != 'tpo':
        return redirect(url_for('login'))
    title       = request.form.get('title','')
    company     = request.form.get('company','')
    description = request.form.get('description','')
    deadline    = request.form.get('deadline','')
    conn = get_db()
    if not conn:
        flash('Database connection failed.', 'error')
        return redirect(url_for('add_job_posting'))
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO job_postings (title,company,description,posted_date,application_deadline) "
            "VALUES (%s,%s,%s,NOW(),%s)",
            (title, company, description, deadline)
        )
        conn.commit(); cur.close(); conn.close()
        return redirect(url_for('tpo_welcome'))
    except Error as e:
        flash(f'Error: {e}', 'error')
        return redirect(url_for('add_job_posting'))

@app.route('/edit_job', methods=['GET','POST'])
def edit_job():
    if session.get('userType') != 'tpo':
        return redirect(url_for('login'))
    if request.method == 'POST':
        job_id      = request.form.get('job_id')
        title       = request.form.get('title','')
        company     = request.form.get('company','')
        description = request.form.get('description','')
        deadline    = request.form.get('deadline','')
        conn = get_db()
        if conn:
            cur = conn.cursor()
            cur.execute(
                "UPDATE job_postings SET title=%s,company=%s,description=%s,application_deadline=%s WHERE id=%s",
                (title, company, description, deadline, job_id)
            )
            conn.commit(); cur.close(); conn.close()
        return redirect(url_for('tpo_welcome'))

    job_id = request.args.get('id')
    job = None
    if job_id:
        conn = get_db()
        if conn:
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT * FROM job_postings WHERE id=%s", (job_id,))
            job = cur.fetchone(); cur.close(); conn.close()
    if not job:
        return "Job not found.", 404
    return render_template('edit_job.html', job=job)

@app.route('/delete_job')
def delete_job():
    if session.get('userType') != 'tpo':
        return redirect(url_for('login'))
    job_id = request.args.get('id')
    if job_id:
        conn = get_db()
        if conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM job_postings WHERE id=%s", (job_id,))
            conn.commit(); cur.close(); conn.close()
    return redirect(url_for('tpo_welcome'))

# ─────────────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)
