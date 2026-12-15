from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.concurrency import run_in_threadpool

from .database import get_engine
from .models import Base
from .routes import documents, questions


@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = get_engine()
    await run_in_threadpool(Base.metadata.create_all, engine)
    try:
        yield
    finally:
        await run_in_threadpool(engine.dispose)


app = FastAPI(title="PDF Q&A", lifespan=lifespan)
app.include_router(documents.router)
app.include_router(questions.router)
