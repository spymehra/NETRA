workspaces = {}

def add_workspace_log(name, command, response):
    workspaces.setdefault(name, []).append({
        "command": command,
        "response": response
    })

def get_workspace_logs(name):
    return workspaces.get(name, [])