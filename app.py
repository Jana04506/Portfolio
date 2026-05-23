from flask import Flask, render_template, request
import os

import sqlite3

app = Flask(__name__)

# =========================
# CREATE DATABASE
# =========================

def init_db():

    conn = sqlite3.connect('portfolio.db')

    cur = conn.cursor()

    cur.execute('''

        CREATE TABLE IF NOT EXISTS contacts(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL

        )

    ''')

    conn.commit()
    conn.close()


# Run Database Creation
init_db()

# =========================
# HOME PAGE
# =========================

@app.route('/')
def home():

    return render_template('index.html')


# =========================
# CONTACT FORM
# =========================

@app.route('/contact', methods=['POST'])
def contact():

    # Get Form Data
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    # Connect Database
    conn = sqlite3.connect('portfolio.db')

    cur = conn.cursor()

    # Insert Data
    cur.execute(

        "INSERT INTO contacts(name,email,message) VALUES(?,?,?)",

        (name, email, message)

    )

    conn.commit()
    conn.close()

    return '''

    <h1 style="font-family:Arial;
               text-align:center;
               margin-top:100px;
               color:green;">

        Message Sent Successfully!

    </h1>

    <center>

        <a href="/">

            Go Back

        </a>

    </center>

    '''


# =========================
# RUN FLASK APP
# =========================


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 10000))

    app.run(host="0.0.0.0", port=port)
