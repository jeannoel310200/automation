from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import Field

import os
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=os.getenv("ENV",".env"),extra="ignore")

    email : str = Field(...,alias="EMAIL")
    password : str = Field(...,alias="PASSWORD")

    zavoka_email : str = Field(...,alias="ZAVOKA_EMAIL")
    zavoka_email_password : str = Field(...,alias="ZAVOKA_EMAIL_PASSWORD")
    zavoka_first_name : str = Field(...,alias="ZAVOKA_FIRST_NAME")
    zavoka_last_name : str = Field(...,alias="ZAVOKA_FIRST_NAME")

@lru_cache
def get_settings() -> Settings:
    return Settings()