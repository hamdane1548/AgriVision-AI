# load the settings files

from pydantic_settings import SettingsConfigDict , BaseSettings
from loguru import logger as log
from pathlib import Path
from pydantic import ValidationError
BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"
class Settings(BaseSettings):
    DEBUG: bool 
    APP_NAME: str 
    APP_VERSION: str 
    #aws env
    AWS_DEFAULT_REGION: str
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    S3_ENDPOINT_URL: str
    S3_BUCKET_NAME: str
    # postgres
    DATABASE_URL: str
    model_config = SettingsConfigDict(env_file=ENV_FILE,env_file_encoding='utf-8')
    @classmethod
    def load_env(cls)->"Settings":
        try:
            return cls()
        except ValidationError as error:
            log.error(f"Invalid environment configuration: {error}")
            raise

