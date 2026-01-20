from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import EmailStr
from typing import Literal

class Settings(BaseSettings):
    ENV: Literal["DEV", "PROD"]
    REDIS_HOST: str
    REDIS_PORT: int 
    REDIS_DB: int
    REDIS_PASSWORD: str
    REDIS_USERNAME: str
    RABBITMQ_USERNAME: str
    RABBITMQ_PASSWORD: str
    RABBITMQ_HOST: str
    RABBITMQ_PORT: str
    RESEND_API_KEY: str
    MAIL_FROM: str
    B2_APP_KEY_ID: str
    B2_APP_KEY: str
    B2_BUCKET: str
    B2_S3_ENDPOINT: str

    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()