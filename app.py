from flask import Flask, render_template, redirect, url_for, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("aerotrack.db")
    cursor = connection.cursor()

    # Open faults
    cursor.execute("SELECT COUNT(*) FROM faults WHERE status='Open'")
    open_faults = cursor.fetchone()[0]

    # Critical faults (High Priority)
    cursor.execute("SELECT COUNT(*) FROM faults WHERE priority='High'")
    critical_faults = cursor.fetchone()[0]

    # Completed faults
    cursor.execute("SELECT COUNT(*) FROM faults WHERE status='Completed'")
    completed_faults = cursor.fetchone()[0]

    # Total faults
    cursor.execute("SELECT COUNT(*) FROM faults")
    total_faults = cursor.fetchone()[0]

    connection.close()

    return render_template(
        "dashboard.html",
        open_faults=open_faults,
        critical_faults=critical_faults,
        completed_faults=completed_faults,
        total_faults=total_faults
    )


@app.route("/login")
def fake_login():
    return redirect(url_for("dashboard"))


@app.route("/report")
def report():
    return render_template("report.html")


@app.route("/submit", methods=["POST"])
def submit():

    aircraft = request.form["aircraft"]
    system = request.form["system"]
    priority = request.form["priority"]
    description = request.form["description"]

    connection = sqlite3.connect("aerotrack.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO faults
        (aircraft, system, priority, description, status)
        VALUES (?, ?, ?, ?, ?)
    """, (aircraft, system, priority, description, "Open"))

    connection.commit()
    connection.close()

    return redirect("/faults")


@app.route("/faults")
def faults():

    connection = sqlite3.connect("aerotrack.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM faults")
    faults = cursor.fetchall()

    connection.close()

    return render_template("faults.html", faults=faults)


# Complete fault
@app.route("/complete/<int:fault_id>")
def complete(fault_id):

    connection = sqlite3.connect("aerotrack.db")
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE faults SET status='Completed' WHERE id=?",
        (fault_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/faults")


# Delete fault
@app.route("/delete/<int:fault_id>")
def delete(fault_id):

    connection = sqlite3.connect("aerotrack.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM faults WHERE id=?",
        (fault_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/faults")


if __name__ == "__main__":
    app.run(debug=True)