from fastapi import FastAPI
from app.routers import admin
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base

from app.models.user import User
from app.models.investment import Investment

from app.routers.auth import router as auth_router
from app.routers.investment import router as investment_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Portfolio Tracker API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(investment_router)
app.include_router(admin.router)

@app.get("/")
def home():
    return {
        "message": "Portfolio Tracker API Running"
    }