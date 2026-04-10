import html

def display_profile_vulnerable(username_input):
    # כאן הפגיעות - הדבקה ישירה של הטקסט ל-HTML
    html_page = f"<html><body><h1>Profile: {username_input}</h1></body></html>"
    print("\n[VULNERABLE SERVER] Rendering Page...")
    print(f"HTML Output: {html_page}")
    
    if "<script>" in username_input:
        print("\n[!!!] ALERT: XSS payload detected in HTML output!")

def display_profile_secure(username_input):
    # התיקון - שימוש ב-HTML Escaping
    sanitized_input = html.escape(username_input)
    html_page = f"<html><body><h1>Profile: {sanitized_input}</h1></body></html>"
    print("\n[SECURE SERVER] Rendering Page...")
    print(f"HTML Output: {html_page}")

if __name__ == "__main__":
    print("--- XSS Vulnerability Lab ---")
    user_data = input("Enter your username: ")
    
    print("\n--- Testing Vulnerable Version ---")
    display_profile_vulnerable(user_data)
    
    print("\n--- Testing Secure Version ---")
    display_profile_secure(user_data)