import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "FDE API")
    VERSION: str = os.getenv("VERSION", "1.0")

settings = Settings()
