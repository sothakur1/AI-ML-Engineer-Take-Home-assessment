from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration.

    Values are read from environment variables or a .env file.
    """

    API_V1_PREFIX: str = "/api/v1"
    NOVEMBER7_BASE_URL: str = "https://november7-730026606190.europe-west1.run.app"

    class Config:
        env_file = ".env"


settings = Settings()
