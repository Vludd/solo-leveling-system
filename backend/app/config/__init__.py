from os import getenv
from dotenv import load_dotenv


load_dotenv()

APP_HOST: str = getenv("APP_HOST", "localhost")
APP_PORT: int = int(getenv("APP_PORT", 8000)) 

DEBUG: bool = getenv("DEBUG", "False").lower() == "true"

JWT_SECRET_KEY = getenv("JWT_SECRET_KEY", "")
JWT_ALGORITHM = getenv("JWT_ALGORITHM", "")
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", 30))
