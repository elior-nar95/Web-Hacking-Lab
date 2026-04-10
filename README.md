# SQL Injection Lab & Prevention

## Overview
A hands-on laboratory demonstrating the dangers of SQL Injection (SQLi) and how to implement secure coding practices.

## Components
* **vulnerable_app.py:** A mock login system vulnerable to string-interpolation SQLi.
* **sql_scanner.py:** A basic automation script to test for SQLi payloads.
* **Secure Implementation:** Demonstrates the use of Parameterized Queries (Prepared Statements) to mitigate the risk.

## How to test the vulnerability
Run `python3 vulnerable_app.py` and enter the following payload as the username:
`' OR '1'='1`

## How it was fixed
The code was updated to use placeholders (`?`) instead of f-strings, ensuring that user input is never executed as code.