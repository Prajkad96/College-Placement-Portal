-- ============================================================
--  Placement Cell  –  MySQL Database Setup
--  Run this script in phpMyAdmin or MySQL CLI before starting
-- ============================================================

CREATE DATABASE IF NOT EXISTS placement
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE placement;

-- ── Students ─────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS students (
  id         INT          AUTO_INCREMENT PRIMARY KEY,
  first_name VARCHAR(100) NOT NULL,
  last_name  VARCHAR(100) NOT NULL,
  email      VARCHAR(150) NOT NULL UNIQUE,
  phone      VARCHAR(20),
  birthdate  DATE,
  password   VARCHAR(255) NOT NULL,
  branch     VARCHAR(100),
  resume     VARCHAR(255),
  created_at TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
);

-- ── TPO ──────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS tpo (
  id         INT          AUTO_INCREMENT PRIMARY KEY,
  first_name VARCHAR(100) NOT NULL,
  last_name  VARCHAR(100) NOT NULL,
  email      VARCHAR(150) NOT NULL UNIQUE,
  phone      VARCHAR(20),
  password   VARCHAR(255) NOT NULL,
  created_at TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
);

-- ── Job Postings ─────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS job_postings (
  id                   INT          AUTO_INCREMENT PRIMARY KEY,
  title                VARCHAR(200) NOT NULL,
  company              VARCHAR(200) NOT NULL,
  description          TEXT,
  posted_date          DATETIME     DEFAULT CURRENT_TIMESTAMP,
  application_deadline DATE,
  created_at           TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
);

-- ── Sample seed data (optional) ──────────────────────────────────────────────
-- Uncomment to insert demo records:

-- INSERT INTO tpo (first_name, last_name, email, phone, password) VALUES
-- ('Rahul', 'Patil', 'tpo@sspmcoe.edu.in', '9876543210', 'tpo123');

-- INSERT INTO students (first_name, last_name, email, phone, birthdate, password, branch, resume) VALUES
-- ('Amit', 'Sharma', 'amit@student.com', '9123456789', '2002-06-15', 'student123', 'Computer', '');

-- INSERT INTO job_postings (title, company, description, application_deadline) VALUES
-- ('Software Engineer', 'TCS', 'Developing enterprise applications. B.Tech CS/IT required.', '2024-06-30'),
-- ('Data Analyst', 'Infosys', 'Analyzing data and building dashboards. Python/SQL skills needed.', '2024-07-15');
