from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="BODHAI_", env_file=".env", extra="ignore")

    app_name: str = "BodhAI API"
    data_dir: str = ".data" 


settings = Settings()