from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "your_secret_key_here"   # change this for security

# ----------------------
# Database connection
# ----------------------
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",                       # default XAMPP user
            password="",                        # leave empty if no password
            database="digital_student_tracker"  # your DB name
        )
        return conn
    except Error as e:
        print("❌ Database connection failed:", e)
        return None


# ----------------------
# Routes
# ----------------------

@app.route('/')
def home():
    return render_template("login.html")      # your login page


@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = get_db_connection()
    if conn is None:
        return "Database connection failed!"

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        session['user_id'] = user['id']
        session['role'] = user['role']
        return redirect(url_for('dashboard'))
    else:
        return "Invalid credentials, please try again."


@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('home'))
    return f"Welcome to the Dashboard, User ID: {session['user_id']}"


@app.route('/logout')
def logout():
    session.clear()
    return render_template("logout.html")     # your logout page


# ----------------------
# Run the App
# ----------------------
if __name__ == "__main__":
    app.run(debug=True)
