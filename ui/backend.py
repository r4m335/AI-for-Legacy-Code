from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import subprocess
import os
import shutil

app = FastAPI(title="AI Legacy Modernization API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

WORKSPACE_DIR = r"c:\mini project\AI for Legacy Code"
UPLOAD_DIR = os.path.join(WORKSPACE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/status")
def get_status():
    return {"status": "Online", "engine": "Enterprise System Modernization Engine"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": file.filename, "path": file_path}

@app.get("/download/{filename}")
def download_file(filename: str):
    file_path = os.path.join(WORKSPACE_DIR, filename)
    if os.path.exists(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="File not found")

@app.get("/results")
def get_results():
    # List important generated files
    results = []
    files = [f for f in os.listdir(WORKSPACE_DIR) if f.endswith(("_main.py", "_openapi.yaml", ".log", "migration_script.py"))]
    return {"files": files}

@app.post("/analyze")
def run_analyze(source: str = "examples/sample.cbl", domain: str = "banking"):
    try:
        # Use absolute path if it's an uploaded file
        if not os.path.exists(source) and os.path.exists(os.path.join(UPLOAD_DIR, source)):
            source = os.path.join(UPLOAD_DIR, source)
            
        cmd = ["python", "cli/main.py", "analyze", source, "--domain", domain]
        result = subprocess.run(cmd, cwd=WORKSPACE_DIR, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": "."})
        return {"output": result.stdout, "error": result.stderr}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/orchestrate")
def run_orchestrate(source: str = "examples/sample.cbl"):
    try:
        if not os.path.exists(source) and os.path.exists(os.path.join(UPLOAD_DIR, source)):
            source = os.path.join(UPLOAD_DIR, source)

        cmd = ["python", "cli/main.py", "orchestrate", source]
        result = subprocess.run(cmd, cwd=WORKSPACE_DIR, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": "."})
        return {"output": result.stdout, "error": result.stderr}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
