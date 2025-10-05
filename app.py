import os
import sqlite3
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from helpers import login_required
from datetime import datetime

# Configure application
app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


# Database helper functions
def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect('finance.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database with required tables"""
    conn = get_db_connection()
    
    # Create users table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            hash TEXT NOT NULL
        )
    ''')
    
    # Create notes table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()


# Initialize database on startup
init_db()


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show all notes for the logged-in user"""
    conn = get_db_connection()
    notes = conn.execute(
        "SELECT * FROM notes WHERE user_id = ? ORDER BY timestamp DESC",
        (session["user_id"],)
    ).fetchall()
    conn.close()
    
    return render_template("index.html", notes=notes)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # Forget any user_id
    session.clear()
    
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        
        # Validate input
        if not username:
            flash("Must provide username", "danger")
            return render_template("register.html")
        
        if not password:
            flash("Must provide password", "danger")
            return render_template("register.html")
        
        if not confirmation:
            flash("Must confirm password", "danger")
            return render_template("register.html")
        
        if password != confirmation:
            flash("Passwords do not match", "danger")
            return render_template("register.html")
        
        # Check if username already exists
        conn = get_db_connection()
        existing_user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        
        if existing_user:
            conn.close()
            flash("Username already exists", "danger")
            return render_template("register.html")
        
        # Insert new user into database
        hash_password = generate_password_hash(password)
        conn.execute(
            "INSERT INTO users (username, hash) VALUES (?, ?)",
            (username, hash_password)
        )
        conn.commit()
        
        # Log user in automatically
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        session["user_id"] = user["id"]
        conn.close()
        
        flash("Registered successfully!", "success")
        return redirect("/")
    
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""
    # Forget any user_id
    session.clear()
    
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        # Validate input
        if not username:
            flash("Must provide username", "danger")
            return render_template("login.html")
        
        if not password:
            flash("Must provide password", "danger")
            return render_template("login.html")
        
        # Query database for username
        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()
        
        # Check if user exists and password is correct
        if user is None or not check_password_hash(user["hash"], password):
            flash("Invalid username and/or password", "danger")
            return render_template("login.html")
        
        # Remember which user has logged in
        session["user_id"] = user["id"]
        
        flash("Logged in successfully!", "success")
        return redirect("/")
    
    return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""
    # Forget any user_id
    session.clear()
    flash("Logged out successfully!", "info")
    return redirect("/login")


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    """Add a new note"""
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")
        
        # Validate input
        if not title:
            flash("Must provide a title", "danger")
            return render_template("add.html")
        
        if not content:
            flash("Must provide content", "danger")
            return render_template("add.html")
        
        # Insert note into database
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO notes (user_id, title, content) VALUES (?, ?, ?)",
            (session["user_id"], title, content)
        )
        conn.commit()
        conn.close()
        
        flash("Note added successfully!", "success")
        return redirect("/")
    
    return render_template("add.html")


@app.route("/delete/<int:note_id>", methods=["POST"])
@login_required
def delete(note_id):
    """Delete a note"""
    conn = get_db_connection()
    
    # Check if note belongs to current user
    note = conn.execute(
        "SELECT * FROM notes WHERE id = ? AND user_id = ?",
        (note_id, session["user_id"])
    ).fetchone()
    
    if note is None:
        conn.close()
        flash("Note not found or unauthorized", "danger")
        return redirect("/")
    
    # Delete the note
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()
    
    flash("Note deleted successfully!", "success")
    return redirect("/")


if __name__ == '__main__':
    app.run(debug=True)

