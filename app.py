
import os
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "careerconnect-local-dev-key")
DB_PATH = Path(__file__).with_name("careerconnect.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                location TEXT NOT NULL,
                job_type TEXT NOT NULL,
                description TEXT NOT NULL
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        if count == 0:
            sample_jobs = [
                ("Junior Python Developer", "BrightTech", "Delhi", "Full-time",
                 "Work with Python, Flask and databases. Suitable for entry-level applicants."),
                ("Data Analyst Intern", "Insight Labs", "Gurugram", "Internship",
                 "Assist with Excel reports, data cleaning and dashboard preparation."),
                ("Frontend Developer", "PixelWorks", "Remote", "Full-time",
                 "Build responsive web pages using HTML, CSS and JavaScript.")
            ]
            conn.executemany(
                "INSERT INTO jobs (title, company, location, job_type, description) VALUES (?, ?, ?, ?, ?)",
                sample_jobs
            )

@app.route("/")
def home():
    with get_db() as conn:
        jobs = conn.execute("SELECT * FROM jobs ORDER BY id DESC LIMIT 3").fetchall()
    return render_template("index.html", jobs=jobs)

@app.route("/jobs")
def jobs():
    keyword = request.args.get("q", "").strip()
    location = request.args.get("location", "").strip()
    query = "SELECT * FROM jobs WHERE (title LIKE ? OR company LIKE ?) AND location LIKE ? ORDER BY id DESC"
    pattern = f"%{keyword}%"
    with get_db() as conn:
        results = conn.execute(query, (pattern, pattern, f"%{location}%")).fetchall()
    return render_template("jobs.html", jobs=results, q=keyword, location=location)

@app.route("/post-job", methods=["GET", "POST"])
def post_job():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        company = request.form.get("company", "").strip()
        location = request.form.get("location", "").strip()
        job_type = request.form.get("job_type", "").strip()
        description = request.form.get("description", "").strip()
        if not all([title, company, location, job_type, description]):
            flash("Please fill in every field.")
            return redirect(url_for("post_job"))
        with get_db() as conn:
            conn.execute(
                "INSERT INTO jobs (title, company, location, job_type, description) VALUES (?, ?, ?, ?, ?)",
                (title, company, location, job_type, description)
            )
        flash("Job posted successfully.")
        return redirect(url_for("jobs"))
    return render_template("post_job.html")

init_db()

if __name__ == "__main__":
    app.run(debug=False)
