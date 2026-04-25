import threading

tasks = {}

def run_async(task_id, func):
    def wrapper():
        tasks[task_id]["status"] = "done"
        tasks[task_id]["result"] = func()

    tasks[task_id] = {"status": "running", "result": None}
    threading.Thread(target=wrapper).start()

def get_task(task_id):
    return tasks.get(task_id, {})