from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "plateforward-demo-key"
DB = Path(__file__).with_name("plateforward.db")

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS donations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor TEXT NOT NULL, food TEXT NOT NULL, quantity TEXT NOT NULL,
            location TEXT NOT NULL, phone TEXT NOT NULL,
            notes TEXT, status TEXT NOT NULL DEFAULT 'Available'
        )""")
        count = con.execute("SELECT COUNT(*) FROM donations").fetchone()[0]
        if count == 0:
            con.executemany("""INSERT INTO donations
                (donor, food, quantity, location, phone, notes, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)""", [
                ("Green Leaf Cafe", "Vegetable rice & curry", "12 meal boxes", "BTM Layout, Bengaluru", "9000000001", "Prepared today; collect before 2 PM", "Available"),
                ("Ananya", "Fresh bananas", "5 kg", "HSR Layout, Bengaluru", "9000000002", "Ripe and ready for pickup", "Available"),
                ("Campus Canteen", "Chapati and dal", "20 portions", "Electronic City, Bengaluru", "9000000003", "Packed in clean food-grade containers", "Claimed")
            ])

@app.route("/")
def index():
    with connect() as con:
        donations = con.execute("SELECT * FROM donations ORDER BY id DESC").fetchall()
        stats = {
            "total": con.execute("SELECT COUNT(*) FROM donations").fetchone()[0],
            "available": con.execute("SELECT COUNT(*) FROM donations WHERE status='Available'").fetchone()[0],
            "claimed": con.execute("SELECT COUNT(*) FROM donations WHERE status='Claimed'").fetchone()[0]
        }
    return render_template("index.html", donations=donations, stats=stats)

@app.route("/donate", methods=["POST"])
def donate():
    data = [request.form.get(k, "").strip() for k in ("donor","food","quantity","location","phone")]
    notes = request.form.get("notes", "").strip()
    if not all(data):
        flash("Please complete all required fields.", "error")
        return redirect(url_for("index"))
    with connect() as con:
        con.execute("""INSERT INTO donations (donor,food,quantity,location,phone,notes)
            VALUES (?,?,?,?,?,?)""", (*data, notes))
    flash("Your food donation has been listed. Thank you for sharing!", "success")
    return redirect(url_for("index"))

@app.route("/claim/<int:donation_id>", methods=["POST"])
def claim(donation_id):
    with connect() as con:
        cur = con.execute("UPDATE donations SET status='Claimed' WHERE id=? AND status='Available'", (donation_id,))
    flash("Donation successfully marked as claimed." if cur.rowcount else "This donation is no longer available.", "success" if cur.rowcount else "error")
    return redirect(url_for("index"))

# Initialize database when the application starts
init_db()

if __name__ == "__main__":
    app.run(debug=True)
