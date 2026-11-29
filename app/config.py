from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    api_url: str = "https://jsonplaceholder.typicode.com/posts"
    postgres_user: str = "pipeline"
    postgres_password: str = "pipeline"
    postgres_db: str = "pipeline"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    log_level: str = "INFO"

    @property
    def dsn(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()