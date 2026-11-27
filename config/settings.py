import os
from dotenv import load_dotenv

load_dotenv()


def get_env(key):
    value = os.getenv(key)

    if value is None:
        raise ValueError(f"Missing required environment variable: {key}")
    return value


BASE_URL = get_env("BASE_URL")
ENVIRONMENT = get_env("ENVIRONMENT")
HEADLESS = get_env("HEADLESS").lower() == "true"
SLOWMO = int(get_env("SLOWMO"))
