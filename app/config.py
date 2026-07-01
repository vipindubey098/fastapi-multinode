from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    APP_NAME = os.getenv("APP_NAME")

    HOST = os.getenv("HOST")

    PORT = int(os.getenv("PORT"))

    MONGO_URL = os.getenv("MONGO_URL")

    DATABASE_NAME = os.getenv("DATABASE_NAME")

    JWT_SECRET = os.getenv("JWT_SECRET")

settings = Settings()