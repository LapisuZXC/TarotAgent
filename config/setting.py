from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    auth_key: str | None = os.getenv("auth_key")


settings = Settings()
