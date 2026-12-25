from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "FastAPI Application"
    debug: bool = False
    database_url: str

    # jwt
    jwt_secret_key: SecretStr
    jwt_algorithm: str
    access_token_expire_minutes: int
    refresh_token_expire_days: int
    

settings = Settings()