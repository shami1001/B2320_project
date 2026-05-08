from db_config import get_db_connection

conn = get_db_connection()
cursor = conn.cursor()

cursor.execute('''
INSERT INTO users (username, password, name, role, year, department, native_place)
VALUES ('student1', 'student123', 'Student One', 'student', 2, 'BCA', 'Salem')
''')

cursor.execute('''
INSERT INTO users (username, password, name, role)
VALUES ('warden1', 'warden123', 'Warden One', 'warden')
''')

cursor.execute('''
INSERT INTO users (username, password, name, role)
VALUES ('admin1', 'admin123', 'Admin One', 'admin')
''')

conn.commit()
conn.close()

print("Sample users inserted.")
