from fastapi import FastAPI
import socket

from routers import users
from routers import auth
from routers import health

app = FastAPI()

@app.get("/")
async def root():
    return {
        "message": "FastAPI Running",
        "instance": socket.gethostname()
    }

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(health.router)