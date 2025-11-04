# Backend Connection

# 1. DATABASE CONNECTIONS
# =====================

# SQLite Connection
'''
import sqlite3

def connect_sqlite(db_path="database.db"):
    """Connect to SQLite database"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        print(f"Connected to SQLite database: {db_path}")
        return conn, cursor
    except sqlite3.Error as e:
        print(f"SQLite connection error: {e}")
        return None, None

# MySQL Connection (requires mysql-connector-python)
import mysql.connector

def connect_mysql():
    """Connect to MySQL database"""
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='your_username',
            password='your_password',
            database='your_database'
        )
        cursor = conn.cursor()
        print("Connected to MySQL database")
        return conn, cursor
    except mysql.connector.Error as e:
        print(f"MySQL connection error: {e}")
        return None, None

# PostgreSQL Connection (requires psycopg2)
import psycopg2

def connect_postgresql():
    """Connect to PostgreSQL database"""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="your_database",
            user="your_username",
            password="your_'''

# Python Login Page Examples
# ==========================


<!DOCTYPE html>
<html>
<head>
<title>Login</title>
<style>
    body{ font-family: Arial, sans-serif; max-width: 400px; margin: 50px auto; }
    .form-group { margin: 15px 0; }
    label { display: block; margin-bottom: 5px; }
    input[type="text"], input[type="password"] { width: 100%; padding: 8px; }
    button { background: #007bff; color: white; padding: 10px 20px; border: none; cursor: pointer; }
    .alert { padding: 10px; margin: 10px 0; border-radius: 4px; }
    .alert-error { background: #f8d7da; color: #721c24; }
    .alert-success { background: #d4edda; color: #155724; }
    </style>
</head>
<body>
    <h2>Login</h2>
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for category, message in messages %}
                <div class="alert alert-{{ category }}">{{ message }}</div>
            {% endfor %}
        {% endif %}
    {% endwith %}
    
    <form method="POST">
        <div class="form-group">
            <label>Username:</label>
            <input type="text" name="username" required>
        </div>
        <div class="form-group">
            <label>Password:</label>
            <input type="password" name="password" required>
        </div>
        <button type="submit">Login</button>
        <a href="{{ url_for('register') }}">Register</a>
    </form>
</body>
</html>

from flask import Flask, render_template, request, redirect, url_for, session, flash
import hashlib
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Database setup
def init_db():
    """Initialize the database with users table"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT
        )
    ''')
    
    # Create a default admin user (password: admin123)
    hashed_password = hashlib.sha256('admin123'.encode()).hexdigest()
    cursor.execute('''
        INSERT OR IGNORE INTO users (username, password, email) 
        VALUES (?, ?, ?)
    ''', ('admin', hashed_password, 'admin@example.com'))
    
    conn.commit()
    conn.close()

def verify_user(username, password):
    """Verify user credentials"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', 
                  (username, hashed_password))
    user = cursor.fetchone()
    conn.close()
    return user

def create_user(username, password, email):
    """Create a new user"""
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute('INSERT INTO users (username, password, email) VALUES (?, ?, ?)',
                      (username, hashed_password, email))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False  # Username already exists

def login_required(f):
    """Decorator to require login for certain routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page"""
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = verify_user(username, password)
        if user:
            session['username'] = username
            session['user_id'] = user[0]
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        
        if create_user(username, password, email):
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username already exists', 'error')
    
    return render_template('register.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard page (requires login)"""
    return render_template('dashboard.html', username=session['username'])

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('login'))

# 2. DESKTOP GUI LOGIN (Tkinter)
# ==============================

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class LoginApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Login System")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # Center the window
        self.center_window()
        
        # Load users from file
        self.users_file = "users.json"
        self.load_users()
        
        self.create_widgets()
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.root.winfo_screenheight() // 2) - (300 // 2)
        self.root.geometry(f"400x300+{x}+{y}")
    
    def load_users(self):
        """Load users from JSON file"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r') as f:
                    self.users = json.load(f)
            except:
                self.users = {}
        else:
            # Create default users
            self.users = {
                "admin": "admin123",
                "user": "user123"
            }
            self.save_users()
    
    def save_users(self):
        """Save users to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(self.users, f, indent=2)
    
    def create_widgets(self):
        """Create the login interface"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Login System", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Username frame
        username_frame = ttk.Frame(main_frame)
        username_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(username_frame, text="Username:").pack(anchor=tk.W)
        self.username_entry = ttk.Entry(username_frame, font=("Arial", 10))
        self.username_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Password frame
        password_frame = ttk.Frame(main_frame)
        password_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(password_frame, text="Password:").pack(anchor=tk.W)
        self.password_entry = ttk.Entry(password_frame, show="*", font=("Arial", 10))
        self.password_entry.pack(fill=tk.X, pady=(5, 0))
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        # Login button
        login_btn = ttk.Button(button_frame, text="Login", command=self.login)
        login_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Register button
        register_btn = ttk.Button(button_frame, text="Register", command=self.show_register)
        register_btn.pack(side=tk.LEFT)
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="", foreground="red")
        self.status_label.pack(pady=10)
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda event: self.login())
        
        # Focus on username entry
        self.username_entry.focus()
    
    def login(self):
        """Handle login attempt"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            self.status_label.config(text="Please enter both username and password")
            return
        
        if username in self.users and self.users[username] == password:
            self.status_label.config(text="Login successful!", foreground="green")
            messagebox.showinfo("Success", f"Welcome, {username}!")
            self.show_dashboard(username)
        else:
            self.status_label.config(text="Invalid username or password", foreground="red")
            self.password_entry.delete(0, tk.END)
    
    def show_register(self):
        """Show registration dialog"""
        register_window = tk.Toplevel(self.root)
        register_window.title("Register")
        register_window.geometry("300x200")
        register_window.resizable(False, False)
        
        # Center the register window
        register_window.update_idletasks()
        x = (register_window.winfo_screenwidth() // 2) - (300 // 2)
        y = (register_window.winfo_screenheight() // 2) - (200 // 2)
        register_window.geometry(f"300x200+{x}+{y}")
        
        frame = ttk.Frame(register_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Register New User", font=("Arial", 12, "bold")).pack(pady=(0, 15))
        
        ttk.Label(frame, text="Username:").pack(anchor=tk.W)
        username_entry = ttk.Entry(frame)
        username_entry.pack(fill=tk.X, pady=(5, 10))
        
        ttk.Label(frame, text="Password:").pack(anchor=tk.W)
        password_entry = ttk.Entry(frame, show="*")
        password_entry.pack(fill=tk.X, pady=(5, 15))
        
        def register_user():
            username = username_entry.get().strip()
            password = password_entry.get()
            
            if not username or not password:
                messagebox.showerror("Error", "Please enter both username and password")
                return
            
            if username in self.users:
                messagebox.showerror("Error", "Username already exists")
                return
            
            self.users[username] = password
            self.save_users()
            messagebox.showinfo("Success", "User registered successfully!")
            register_window.destroy()
        
        ttk.Button(frame, text="Register", command=register_user).pack()
        
        username_entry.focus()
    
    def show_dashboard(self, username):
        """Show dashboard window"""
        dashboard_window = tk.Toplevel(self.root)
        dashboard_window.title("Dashboard")
        dashboard_window.geometry("500x400")
        
        frame = ttk.Frame(dashboard_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text=f"Welcome, {username}!", 
                 font=("Arial", 16, "bold")).pack(pady=20)
        
        ttk.Label(frame, text="You have successfully logged in!").pack(pady=10)
        
        ttk.Button(frame, text="Logout", 
                  command=lambda: [dashboard_window.destroy(), self.clear_fields()]).pack(pady=20)
    
    def clear_fields(self):
        """Clear login fields"""
        self.username_entry.delete(0, tk.END) 
        self.password_entry.delete(0, tk.END)
        self.status_label.config(text="")
        self.username_entry.focus()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

# 3. COMMAND LINE LOGIN
# ====================

def command_line_login():
    """Simple command-line login system"""
    users = {
        "admin": "admin123",
        "user": "user123"
    }
    
    print("=== Command Line Login System ===")
    
    max_attempts = 3
    attempts = 0
    
    while attempts < max_attempts:
        print(f"\nAttempt {attempts + 1} of {max_attempts}")
        username = input("Username: ").strip()
        password = input("Password: ")
        
        if username in users and users[username] == password:
            print(f"\n✓ Login successful! Welcome, {username}!")
            print("You are now logged in to the system.")
            return True
        else:
            attempts += 1
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"✗ Invalid credentials. {remaining} attempts remaining.")
            else:
                print("✗ Maximum attempts exceeded. Access denied.")
    
    return False



if __name__ == "__main__":
    print("Choose login system:")
    print("1. Web-based (Flask)")
    print("2. Desktop GUI (Tkinter)")
    print("3. Command Line")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        print("Starting Flask web server...")
        print("Note: You'll need HTML templates for this to work completely")
        init_db()
        app.run(debug=True, port=5000)
    
    elif choice == "2":
        print("Starting desktop GUI application...")
        app = LoginApp()
        app.run()
    
    elif choice == "3":
        command_line_login()
    
    else:
        print("Invalid choice!") 