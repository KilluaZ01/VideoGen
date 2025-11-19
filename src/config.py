from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str
    comfyui_url: str
    comfyui_api_key: str
    image_storage_path: str

    class Config:
        env_file = ".env"

settings = Settings()