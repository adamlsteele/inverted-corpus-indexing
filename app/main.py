from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.Indexing import Indexing
from app.core.Metadata import Metadata
from app.query.Search import Search

from app.routers.TotalRouter import router as total_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("[API] FastAPI Starting")

    print("[API] Initialising indexing service")
    indexing_service = Indexing(file_path='data/test.csv')
    indexing_service.build_index()

    print("[API] Initialising metadata service")
    metadata_service = Metadata()
    #metadata_service.load("data/files.txt")

    print("[API] Initialising search service")
    search_service = Search(indexing_service=indexing_service, metadata_service=metadata_service)
    print("[API] Attaching search service to app state")
    app.state.search_service = search_service

    yield
    print("[API] Stopping")

app = FastAPI(lifespan=lifespan, title="EMI API", version="pre 1.0")

app.include_router(
    total_router
)