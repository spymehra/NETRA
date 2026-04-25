import requests

def scan_target(url):
    results = []

    try:
        r = requests.get(url, timeout=5)
        headers = r.headers
        body = r.text.lower()

        # 🔐 Security Headers
        if "content-security-policy" not in headers:
            results.append("[!] Missing CSP header")

        if "x-frame-options" not in headers:
            results.append("[!] Missing X-Frame-Options")

        if "x-content-type-options" not in headers:
            results.append("[!] Missing X-Content-Type-Options")

        # 🍪 Cookie flags
        if "set-cookie" in headers:
            cookie = headers.get("set-cookie", "").lower()
            if "httponly" not in cookie:
                results.append("[!] Cookie missing HttpOnly")
            if "secure" not in cookie:
                results.append("[!] Cookie missing Secure flag")

        # 🧪 Input reflection (basic XSS hint)
        test = "netra_test"
        test_url = f"{url}?q={test}"

        r2 = requests.get(test_url)
        if test in r2.text:
            results.append("[!] Input reflection detected (possible XSS)")

        # 🔎 Keywords
        if "sql" in body:
            results.append("[!] SQL keyword found in response")

        return results if results else ["No obvious vulnerabilities"]

    except Exception as e:
        return [f"Scan error: {str(e)}"]