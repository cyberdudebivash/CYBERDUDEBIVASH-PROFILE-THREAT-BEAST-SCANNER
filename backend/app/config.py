from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    APP_NAME = "CYBERDUDEBIVASH® PROFILE-THREAT-BEAST"
    API_KEY = os.getenv("API_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./beast.db")

settings = Settings()
