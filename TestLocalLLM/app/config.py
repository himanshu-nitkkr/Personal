from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./inventory.db"
    SECRET_KEY: str = "change-me-in-production"
    APP_NAME: str = "Inventory Management"

settings = Settings()