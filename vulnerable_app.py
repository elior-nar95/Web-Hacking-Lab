import sqlite3

# יצירת בסיס נתונים זמני בזיכרון
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()
cursor.execute('CREATE TABLE users (username TEXT, password TEXT)')
cursor.execute("INSERT INTO users VALUES ('admin', 'SuperSecret123')     ")
cursor.execute("INSERT INTO users VALUES ('elior', 'CyberMaster2026')   ")

def login_secure(user_input):
    # הדרך הנכונה: משתמשים בסימן שאלה (?) כ-Placeholder
    query = "SELECT * FROM users WHERE username = ?"
    print(f"\n[SERVER-SECURE] Executing Secure Query...")
    
    # המשתנה נשלח בנפרד, ו-SQLite דואג לנטרל תווים מסוכנים כמו '
    cursor.execute(query, (user_input,))
    result = cursor.fetchone()
    
    if result:
        print(f"[SERVER] Login SUCCESS! Welcome, {result[0]}")
    else:
        print("[SERVER] Login FAILED.")

if __name__ == "__main__":
    print("--- Web App Mockup ---")
    username = input("Enter username to login: ")
    login(username)