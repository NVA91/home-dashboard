import json
import os
from fastapi import FastAPI, HTTPException, Header, Depends
from .executor import run_script
from .config import settings

app = FastAPI(title="Home Dashboard API v3")

def get_commands():
    config_path = os.path.join(settings.CONFIG_DIR, "commands.json")
    if not os.path.exists(config_path):
        return []
    with open(config_path, "r") as f:
        return json.load(f)

async def verify_api_key(x_api_key: str = Header(None)):
    if x_api_key != settings.API_SECRET_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return x_api_key

@app.get("/")
async def root():
    return {"message": "Home Dashboard API v3 - Modular System"}

@app.get("/config/commands")
async def list_commands():
    return get_commands()

@app.post("/execute/{command_id}")
async def execute_command(command_id: str, api_key: str = Depends(verify_api_key)):
    commands = get_commands()
    command_entry = next((c for c in commands if c["id"] == command_id), None)
    
    if not command_entry:
        raise HTTPException(status_code=404, detail="Command not defined in config")
    
    script_name = command_entry.get("script")
    if not script_name:
        raise HTTPException(status_code=400, detail="No script defined for this command")
    
    success, output = run_script(script_name)
    
    if success:
        return {"status": "success", "output": output}
    else:
        raise HTTPException(status_code=500, detail=output)

@app.get("/logs/{log_name}")
async def get_logs(log_name: str, api_key: str = Depends(verify_api_key)):
    log_path = os.path.join(settings.LOGS_DIR, f"{log_name}.log")
    if not os.path.exists(log_path):
        return {"content": "No logs found."}
    with open(log_path, "r") as f:
        lines = f.readlines()
        return {"content": "".join(lines[-50:])}
