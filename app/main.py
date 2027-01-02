import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from models import Base
from database import engine
from routers.auth.routes import router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# ----- CORS CONFIG -----
raw_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173")
origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----- SESSION MIDDLEWARE (OAuth) -----
session_secret = os.getenv("SESSION_SECRET_KEY")
if not session_secret:
    raise RuntimeError("SESSION_SECRET_KEY environment variable is not set")
app.add_middleware(SessionMiddleware, secret_key=session_secret)

# ----- CREATE DATABASE TABLES -----
Base.metadata.create_all(bind=engine)


# ----- HEALTH CHECK -----
@app.get("/healthy")
async def check_healthy():
    return {"status": "Healthy"}


# ----- ROUTES -----
app.include_router(router)
