from fastapi import FastAPI, UploadFile, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

# 🔹 Core
from core.brain import think
from core.memory import add_log, get_logs
from core.auth import authenticate
from core.workspace import add_workspace_log, get_workspace_logs
from core.async_tasks import run_async, get_task
from core.http_parser import parse_http_request
from core.vuln_engine import analyze_text
from core.report import generate_report
from core.pdf_report import generate_pdf

# 🔹 Plugins
from plugins.recon_plugin import ReconPlugin
from plugins.analyzer_plugin import AnalyzerPlugin
from plugins.apk_analyzer import analyze_apk
from plugins.vuln_plugin import VulnPlugin

# 🚀 App init
app = FastAPI(title="NETRA v1.0 by SpyMehra 🔥")

# ✅ FIXED STATIC ROUTING
app.mount("/ui", StaticFiles(directory="ui"), name="ui")

@app.get("/")
def home():
    return FileResponse("ui/index.html")


# 🔹 Plugins list
plugins = [
    ReconPlugin(),
    AnalyzerPlugin(),
    VulnPlugin()
]


# 🔹 Request model
class Command(BaseModel):
    text: str
    workspace: str = "default"


# 🔐 Auth check
def check_auth(token):
    return authenticate(token)


# 🚀 COMMAND API
@app.post("/command")
def run_command(cmd: Command, authorization: str = Header(None)):

    if not check_auth(authorization):
        return {"response": "Unauthorized"}

    for p in plugins:
        try:
            res = p.run(cmd.text)

            # 🔥 IMPORTANT FIX
            if res is not None:
                add_workspace_log(cmd.workspace, cmd.text, res)
                return {"response": res}

        except Exception as e:
            return {"response": f"Plugin Error: {str(e)}"}

    # fallback AI
    ai = think(cmd.text)
    add_workspace_log(cmd.workspace, cmd.text, ai)

    return {"response": ai}


# 📂 FILE UPLOAD (APK support)
@app.post("/upload")
async def upload(file: UploadFile):

    path = f"temp_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    if file.filename.lower().endswith(".apk"):
        result = analyze_apk(path)
    else:
        result = f"Uploaded: {file.filename}"

    os.remove(path)

    return {"response": result}


# ⚡ ASYNC SCAN
@app.post("/scan_async")
def scan_async(target: str):
    import subprocess

    def task():
        return subprocess.getoutput(f"nmap -F {target}")

    task_id = f"task_{target}"
    run_async(task_id, task)

    return {"task_id": task_id}


@app.get("/task/{task_id}")
def get_status(task_id: str):
    return get_task(task_id)


# 🌐 HTTP REQUEST PARSER
@app.post("/parse_request")
def parse_request(raw: str):
    return parse_http_request(raw)


# 📜 WORKSPACE LOGS
@app.get("/workspace/{name}")
def workspace_logs(name: str):
    return {"logs": get_workspace_logs(name)}


# 📊 REPORT (TEXT)
@app.get("/report")
def report():
    logs = get_logs()
    return {"report": generate_report(logs)}


# 📄 REPORT (PDF)
@app.get("/report/pdf")
def report_pdf():
    logs = get_logs()
    report_text = generate_report(logs)
    filename = generate_pdf(report_text)

    return FileResponse(filename, media_type="application/pdf", filename=filename)