from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    app_name: str = "API Panadería Alt"
    app_version: str = "2.0.0"
    database_url: str = "sqlite:///./panaderia_alt.sqlite3"
    class Config:
        env_file = ".env"
        extra = "ignore"
settings = Settings()
