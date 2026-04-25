def analyze_text(text):
    t = text.lower()
    issues = []

    if "cookie" in t and "httponly" not in t:
        issues.append("Cookie missing HttpOnly")

    if "<script" in t:
        issues.append("Possible XSS pattern")

    if "=" in t:
        issues.append("Parameters detected")

    return issues if issues else ["No obvious issues"]