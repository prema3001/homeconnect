from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.routers import admin, auth, users

# TODO: replace create_all with Alembic migrations later
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Secure User Management API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,  # never use "*" with credentials
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

# TODO: set up slowapi rate limiter here
# TODO: add a generic exception handler so internal errors never leak details

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(admin.router)


@app.get("/health")
def health():
    return {"status": "ok"}
