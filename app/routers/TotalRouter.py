from fastapi import APIRouter, Depends
from app.query import Search
from app.dependencies import get_search_service
from app.models.Models import Filter

from typing import Annotated

from pydantic import BaseModel


class TotalResponse(BaseModel):
    absolute: int
    relative: float


router = APIRouter(
    prefix="/total",
    tags=["Total"]
)

@router.post(
        "/",
        description="Get total absolute and relative matches to the given query with filters applied",
        response_model=TotalResponse
)

async def get_total_results(query: list[str], filters: list[Filter], search_service: Annotated[Search, Depends(get_search_service)]):
    # Returns an array of tuples (position in file, text ID originated from)
    search_results, total_words = search_service.search(query, filters)
    return TotalResponse(absolute=len(search_results), relative=(len(search_results)/total_words) * 1e6 if total_words > 0 else 0)