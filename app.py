from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home page
@app.route("/")
def index():
    return render_template("index.html")

# Submit feedback
@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        conn = sqlite3.connect("feedback.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO feedback (name, email, message) VALUES (?, ?, ?)",
                       (name, email, message))
        conn.commit()
        conn.close()
        return redirect("/feedbacks")

    return render_template("submit.html")

# View feedbacks
@app.route("/feedbacks")
def feedbacks():
    conn = sqlite3.connect("feedback.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM feedback")
    data = cursor.fetchall()
    conn.close()
    return render_template("feedbacks.html", feedbacks=data)

if __name__ == "__main__":
    app.run(debug=True)
