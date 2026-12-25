import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    REDIS_HOST = os.getenv("REDIS_HOST", "127.0.0.1")
    REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

    CELERY_BROKER_URL = os.getenv(
        "CELERY_BROKER_URL"
    )

    CELERY_RESULT_BACKEND = os.getenv(
        "CELERY_RESULT_BACKEND"
    )


settings = Settings()