from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Mobile Module API"

    DATABASE_URL: str = "postgresql://postgres:sukanya@localhost:5432/mobile"

    JWT_SECRET: str = "MOBILESECRET"
    JWT_ALGORITHM: str = "HS256"

    FIREBASE_SERVER_KEY: str = "YOUR_FCM_SERVER_KEY"

settings = Settings()
