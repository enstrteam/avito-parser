from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    rabbitmq_url: str
    rabbitmq_queue: str = "browse_queue"
    selenium_grid_url: str
    debug: bool = False


settings = Settings()  # pyright: ignore[reportCallIssue]
