# Web Security & Hacking Lab (OWASP Top 10)

## 🛡️ Overview
This repository is a hands-on laboratory for exploring, exploiting, and securing common web vulnerabilities as defined by the OWASP Top 10. It demonstrates both the attack vectors and the defensive implementations.

## 🧪 Labs Included

### 1. SQL Injection (SQLi)
* **Vulnerability:** String interpolation in SQL queries.
* **Exploit:** Using `' OR '1'='1` to bypass authentication.
* **Defense:** Implementation of **Parameterized Queries** (Prepared Statements) using `sqlite3`.
* **File:** `vulnerable_app.py`

### 2. Cross-Site Scripting (XSS)
* **Vulnerability:** Unsanitized user input reflected in HTML.
* **Exploit:** Injecting `<script>alert('Hacked')</script>` into the page.
* **Defense:** Implementation of **Output Encoding/Escaping** using Python's `html` library.
* **File:** `vulnerable_xss.py`

## 🚀 How to Run & Test

### Testing SQLi:
1. Run `python3 vulnerable_app.py`.
2. Input: `' OR '1'='1`.
3. Observe how the secure implementation blocks the bypass.

### Testing XSS:
1. Run `python3 vulnerable_xss.py`.
2. Input: `<script>alert('XSS')</script>`.
3. Observe the difference between the **Vulnerable Output** (script is active) and **Secure Output** (script is escaped).

---
*Created as part of my Cybersecurity and Python Development studies.*