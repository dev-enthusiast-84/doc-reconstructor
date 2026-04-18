# Application configurationimport os

class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GOOGLE_CREDS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

settings = Settings()