import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY environment variable is not set")

ALGORITHM = os.getenv("ALGORITHM", "HS256")

REDIRECT_URI = os.getenv("REDIRECT_URI")
if not REDIRECT_URI:
    raise RuntimeError("REDIRECT_URI environment variable is not set")
