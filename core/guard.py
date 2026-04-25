def is_sensitive(command):
    blocked_keywords = ["exploit", "payload", "attack"]

    for word in blocked_keywords:
        if word in command.lower():
            return True
    return False