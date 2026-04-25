logs = []

def add_log(command, response):
    logs.append({
        "command": command,
        "response": response
    })

def get_logs():
    return logs[-50:]