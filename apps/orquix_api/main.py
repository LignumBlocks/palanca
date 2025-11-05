from fastapi import FastAPI
from .routers import optimizer

app = FastAPI()

app.include_router(optimizer.router)