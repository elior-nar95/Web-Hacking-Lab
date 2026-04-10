import sqlite3

def setup_db():
    # יצירת בסיס נתונים זמני בזיכרון
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE users (username TEXT, password TEXT)')
    cursor.execute("INSERT INTO users VALUES ('admin', 'SuperSecret123')")
    cursor.execute("INSERT INTO users VALUES ('elior', 'CyberMaster2026')")
    return conn, cursor

def login_secure(cursor, user_input):
    # שימוש ב-Placeholder (?) למניעת SQL Injection
    query = "SELECT * FROM users WHERE username = ?"
    print(f"\n[SERVER] Executing Secure Query: SELECT * FROM users WHERE username = '{user_input}' (Sanitized)")
    
    cursor.execute(query, (user_input,))
    result = cursor.fetchone()
    
    if result:
        print(f"[SUCCESS] Login successful! Welcome, {result[0]}")
    else:
        print("[FAILED] Login failed. User not found.")

if __name__ == "__main__":
    connection, db_cursor = setup_db()
    print("--- Secure Login System (SQLi Protected) ---")
    user_in = input("Enter username: ")
    login_secure(db_cursor, user_in)