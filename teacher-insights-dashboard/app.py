from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)
DATABASE = "teacher_data.db"

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_id TEXT,
            teacher_name TEXT,
            activity_type TEXT,
            created_at TEXT,
            subject TEXT,
            class TEXT,
            UNIQUE(teacher_id, activity_type, created_at)
        )
    ''')
    conn.commit()
    conn.close()

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/add_sample_data")
def add_sample_data():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    sample_data = [
        ("T1", "Ashish", "lesson", "2026-02-10", "Math", "7"),
        ("T1", "Ashish", "quiz", "2026-02-12", "Math", "7"),
        ("T2", "Varun", "assessment", "2026-02-11", "Science", "8"),
        ("T2", "Varun", "quiz", "2026-02-13", "Science", "8"),
        ("T1", "Ashish", "lesson", "2026-02-15", "Math", "7"),
    ]

    for data in sample_data:
        try:
            c.execute('''
                INSERT INTO activities
                (teacher_id, teacher_name, activity_type, created_at, subject, class)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', data)
        except:
            pass

    conn.commit()
    conn.close()
    return "Sample Data Inserted"

@app.route("/api/summary")
def summary():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute('''
        SELECT teacher_name,
               SUM(CASE WHEN activity_type='lesson' THEN 1 ELSE 0 END) as lessons,
               SUM(CASE WHEN activity_type='quiz' THEN 1 ELSE 0 END) as quizzes,
               SUM(CASE WHEN activity_type='assessment' THEN 1 ELSE 0 END) as assessments
        FROM activities
        GROUP BY teacher_name
    ''')

    data = c.fetchall()
    conn.close()
    return jsonify(data)

@app.route("/api/weekly")
def weekly():
    teacher = request.args.get("teacher")
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    if teacher:
        c.execute('''
            SELECT created_at, COUNT(*)
            FROM activities
            WHERE teacher_name=?
            GROUP BY created_at
        ''', (teacher,))
    else:
        c.execute('''
            SELECT created_at, COUNT(*)
            FROM activities
            GROUP BY created_at
        ''')

    data = c.fetchall()
    conn.close()
    return jsonify(data)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
