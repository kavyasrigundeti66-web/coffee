from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)


# ---------------- DATABASE ---------------- #

def init_db():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS coffee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        votes INTEGER,
        image TEXT,
        description TEXT
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM coffee")

    if cursor.fetchone()[0] == 0:

        coffees = [

            ("Espresso",0,"espresso.jpg",
             "Strong and rich Italian coffee with bold flavour."),

            ("Latte",0,"latte.jpg",
             "Smooth coffee mixed with creamy steamed milk."),

            ("Cappuccino",0,"cappuccino.jpg",
             "Espresso topped with milk foam."),

            ("Mocha",0,"mocha.jpg",
             "Chocolate flavoured coffee loved by everyone."),

            ("Americano",0,"americano.jpg",
             "Espresso mixed with hot water.")
        ]

        cursor.executemany(
            """
            INSERT INTO coffee(name,votes,image,description)
            VALUES(?,?,?,?)
            """,
            coffees
        )

    conn.commit()
    conn.close()


# ---------------- HOME ---------------- #

@app.route("/")
def home():

    conn = sqlite3.connect("coffee.db")

    # VERY IMPORTANT
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coffee")

    coffees = cursor.fetchall()

    conn.close()

    return render_template("index.html", coffees=coffees)


# ---------------- VOTE ---------------- #

@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)