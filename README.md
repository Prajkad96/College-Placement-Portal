# 🎓 College Placement Cell Portal — Python / Flask

A full-featured college placement management web application **Python (Flask)** with complete CSS styling. Originally developed for **SSPMCOE**, Sindhudurg.

---

## 📸 Pages

| Page | URL | Description |
|---|---|---|
| Home | `/` | Landing page with navbar & hero |
| Features | `/features` | Lists placement cell features |
| How It Works | `/how_it_works` | Step-by-step process guide |
| Contact Us | `/contact` | Address, map, business hours |
| Login | `/login` | Student / TPO login |
| Student Register | `/stud_register` | Student sign-up form |
| TPO Register | `/tpo_register` | TPO sign-up form |
| Student Dashboard | `/student_welcome` | View & apply for jobs |
| TPO Dashboard | `/tpo_welcome` | Manage job postings |
| Add Job | `/add_job_posting` | Add new job listing (TPO) |
| Edit Job | `/edit_job?id=N` | Edit existing listing (TPO) |
| Apply Job | `/apply_job?job_id=N` | Submit job application (Student) |

---

## 🗂 Project Structure

```
placement_full/
│
├── app.py                      ← Main Flask app (all routes & logic)
├── requirements.txt
├── database_setup.sql          ← Run this first in MySQL
├── .gitignore
├── README.md
│
├── templates/                  ← Jinja2 HTML templates
│   ├── base.html               ← Master layout
│   ├── index.html
│   ├── login.html
│   ├── features.html
│   ├── how_it_works.html
│   ├── contact.html
│   ├── stud_register.html
│   ├── tpo_register.html
│   ├── student_welcome.html
│   ├── tpo_welcome.html
│   ├── add_job_posting.html
│   ├── edit_job.html
│   └── apply_job.html
│
├── static/
│   └── css/
│       ├── global.css          ← Shared reset + flash messages
│       ├── index.css           ← Home page + Navbar
│       ├── login.css
│       ├── stud_register.css
│       ├── tpo_register.css
│       ├── student_welcome.css
│       ├── tpo_welcome.css
│       ├── add_job_styles.css
│       ├── edit_job.css
│       ├── info_pages.css      ← Features + How It Works
│       ├── contact.css
│       └── apply_job.css
│
└── uploads/                    ← Student resume uploads (gitignored)
    └── .gitkeep
```

---

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/placement-portal.git
cd placement-portal
```

### 2. Create & activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up the MySQL database
- Start **XAMPP** → start **Apache** and **MySQL**
- Open **phpMyAdmin** → SQL tab → paste and run `database_setup.sql`

### 5. (Optional) Configure DB credentials
Edit the `get_db()` function in `app.py` if your MySQL setup differs:
```python
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',        # your MySQL password
    database='placement'
)
```

### 6. Run the app
```bash
python app.py
```

Visit: **http://127.0.0.1:5000**

---

## 👤 User Roles

| Role | Register at | After Login |
|---|---|---|
| **Student** | `/stud_register` | Browse & apply for jobs |
| **TPO** | `/tpo_register` | Add / edit / delete job postings |

---

## 🔐 Security Note

> Passwords are stored as plain text to match the original PHP project.  
> **Before deploying to production**, hash passwords using:
> ```python
> from werkzeug.security import generate_password_hash, check_password_hash
> ```

---

## 🛠 Tech Stack

- **Backend:** Python 3.x + Flask 3.0
- **Database:** MySQL (via XAMPP / phpMyAdmin)
- **Frontend:** HTML5 + CSS3 (Jinja2 templates, no frameworks)
- **Fonts:** Google Fonts — Inter, Poppins

---

## 📞 College Contact

- **Address:** A/P-Harkul Budruk, State Highway 181, Tal-Kankavali, Sindhudurg, Maharashtra 416602
- **Email:** sspmcoeexam@gmail.com
- **Phone:** 02367 299 214

---

*Developed as a college mini-project — SSPMCOE Placement Cell Portal*
