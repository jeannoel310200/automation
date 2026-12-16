from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import Field

import os
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=os.getenv("ENV",".env"),extra="ignore")

    # --- Zavoka configuration --- #
    first_name : str = Field(...,alias="FIRST_NAME")
    last_name : str = Field(...,alias="FIRST_NAME")
    profession : str = Field(...,alias="PROFESSION")
    autre : str = Field(...,alias="AUTRE")
    email : str = Field(...,alias="EMAIL")
    password : str = Field(...,alias="PASSWORD")

    # --- Ankiziniza configuration --- #
    admin_email : str = Field(...,alias="ADMIN_EMAIL")
    admin_password : str = Field(...,alias="ADMIN_PASSWORD")

@lru_cache
def get_settings() -> Settings:
    return Settings()