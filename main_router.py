from routers import math
from fastapi import FastAPI

app = FastAPI()

app.include_router(
    math.router,
    prefix="/math",
    tags=["Math APIs"]
)