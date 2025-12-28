import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    API_SECRET_KEY: str = os.getenv("API_SECRET_KEY", "default_key")
    SCRIPTS_DIR: str = "/app/scripts"
    LOGS_DIR: str = "/app/logs"
    CONFIG_DIR: str = "/app/config"
    DATA_DIR: str = "/app/data"

settings = Settings()
