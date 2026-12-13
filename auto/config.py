from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import Field

import os
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=os.getenv("ENV",".env"),extra="ignore")

    email : str = Field(...,alias="EMAIL")
    password : str = Field(...,alias="PASSWORD")

@lru_cache
def get_settings() -> Settings:
    return Settings()