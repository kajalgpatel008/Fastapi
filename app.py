from fastapi import FastAPI
from db import create_tables
from auth import router

app = FastAPI()

@app.on_event("startup")
def startup():
    create_tables()

app.include_router(router)