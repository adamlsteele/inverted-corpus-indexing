from fastapi import Request
from app.core import Metadata
from .query.Search import Search

def get_search_service(request: Request) -> Search:
    return request.app.state.search_service