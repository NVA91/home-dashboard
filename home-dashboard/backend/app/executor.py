import subprocess
import os
from .config import settings

def run_script(script_name: str):
    script_path = os.path.join(settings.SCRIPTS_DIR, script_name)
    
    if not os.path.exists(script_path):
        return False, f"Script {script_name} not found"
    
    try:
        result = subprocess.run(
            [script_path],
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr
    except Exception as e:
        return False, str(e)
