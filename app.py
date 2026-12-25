
from flask import Flask, request, render_template_string
import sqlite3
import os
import hashlib

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", "/data/love.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name1 TEXT NOT NULL,
                name2 TEXT NOT NULL,
                percentage INTEGER NOT NULL
            )
        """)

def calculate_love(name1, name2):
    names = sorted([name1.lower().strip(), name2.lower().strip()])
    value = "|".join(names)
    number = int(hashlib.sha256(value.encode()).hexdigest()[:8], 16)
    return number % 101

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body {
            font-family: Arial;
            background: #ffe6ec;
            text-align: center;
            padding: 40px 15px;
        }
        .container {
            background: white;
            max-width: 450px;
            margin: auto;
            padding: 25px;
            border-radius: 15px;
        }
        input, button {
            padding: 12px;
            margin: 8px;
            width: 85%;
            border-radius: 8px;
            border: 1px solid #ddd;
        }
        button {
            background: #e91e63;
            color: white;
            cursor: pointer;
            border: none;
        }
        li { margin: 8px; }
    </style>
</head>
<body>
<div class="container">
    <h1>❤️ Love Calculator ❤️</h1>
    <p>Discover your compatibility!</p>

    <form method="POST">
        <input name="name1" placeholder="First person's name" required>
        <input name="name2" placeholder="Second person's name" required>
        <button type="submit">Calculate Love</button>
    </form>

    {% if result is not none %}
        <h2>{{ name1 }} + {{ name2 }}</h2>
        <h1>{{ result }}% ❤️</h1>
    {% endif %}

    <h3>Previous Calculations</h3>
    <ul>
    {% for item in history %}
        <li>{{ item[0] }} + {{ item[1] }} = {{ item[2] }}%</li>
    {% endfor %}
    </ul>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""

    if request.method == "POST":
        name1 = request.form["name1"].strip()
        name2 = request.form["name2"].strip()

        if not name1 or not name2:
            return "Both names are required", 400

        result = calculate_love(name1, name2)

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO calculations (name1, name2, percentage) VALUES (?, ?, ?)",
                (name1, name2, result)
            )

    with sqlite3.connect(DB_PATH) as conn:
        history = conn.execute(
            "SELECT name1, name2, percentage FROM calculations ORDER BY id DESC LIMIT 10"
        ).fetchall()

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2,
        history=history
    )

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
