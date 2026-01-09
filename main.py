from fastapi import FastAPI
from db import create_tables
from routes.auth import router

app = FastAPI()

@app.on_event("startup")
def startup():
    create_tables()

@app.get("/home")
def home():
    return {"msg": "Home working"}

# 🔥 THIS LINE IS MUST
app.include_router(router)