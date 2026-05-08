from db_config import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

# USERS TABLE
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    name TEXT,
    role TEXT CHECK(role IN ('student', 'warden', 'admin')) NOT NULL,
    year INTEGER,
    department TEXT,
    native_place TEXT
)
''')

# RETURN LOGS
cursor.execute('''
CREATE TABLE IF NOT EXISTS return_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    return_date TEXT,
    return_time TEXT,
    gps_location TEXT,
    FOREIGN KEY (student_id) REFERENCES users(id)
)
''')

# EVENTS
cursor.execute('''
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT,
    event_date TEXT,
    created_by INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(id)
)
''')

# SUGGESTIONS
cursor.execute('''
CREATE TABLE IF NOT EXISTS suggestions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    message TEXT,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES users(id)
)
''')

# OUTPASS REQUESTS (Optional if needed)
cursor.execute('''
CREATE TABLE IF NOT EXISTS outpass_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    reason TEXT,
    from_date TEXT,
    to_date TEXT,
    status TEXT DEFAULT 'pending',
    requested_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES users(id)
)
''')

conn.commit()
conn.close()
print("Database and tables created successfully.")
