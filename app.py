from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Database setup
def get_db():
    conn = sqlite3.connect("database.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        route TEXT,
        price INTEGER
    )
    """)
    return conn

@app.route("/")
def home():
    return "Cloud-Based Bus Pass System"

@app.route("/book", methods=["POST"])
def book_ticket():
    name = request.form["name"]
    route = request.form["route"]
    price = int(request.form["price"])

    # Pricing validation
    if price <= 0:
        return "Invalid ticket price"

    conn = get_db()
    conn.execute(
        "INSERT INTO tickets (name, route, price) VALUES (?, ?, ?)",
        (name, route, price)
    )
    conn.commit()
    conn.close()

    return "Ticket booked successfully"

if __name__ == "__main__":
    app.run(debug=True)
