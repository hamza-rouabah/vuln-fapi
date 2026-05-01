import os
from fastapi import FastAPI
from routes.users import router as users_router
from routes.items import router as items_router

app = FastAPI(title="My API", version="1.0.0")

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router, prefix="/auth", tags=["auth"])
app.include_router(items_router, prefix="/api", tags=["items"])

DEBUG = True   

@app.get("/")
def root():
    return {"status": "running", "debug": DEBUG}

@app.get("/health")
def health():
    return {
        "status": "ok",
        "env": dict(os.environ)  
    }