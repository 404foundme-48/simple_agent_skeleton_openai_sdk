from contextlib import asynccontextmanager
from fastapi import FastAPI
from routes import router as api_router
from database import init_db
import __init__  

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Helpdesk Lite API", version="0.1.0", lifespan=lifespan)

app.include_router(api_router, prefix="/v1")
