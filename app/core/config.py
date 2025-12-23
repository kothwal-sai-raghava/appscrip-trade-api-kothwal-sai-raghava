from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    APP_API_KEY: str = "test-key-123"
    PROJECT_NAME: str = "Trade Opportunities API"

    class Config:
        env_file = ".env"

settings = Settings()