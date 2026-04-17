from fastapi import APIRouter
from app.cache import get_cache, set_cache

router = APIRouter()

@router.get("/data")
async def get_data():
    cached = get_cache("data")
    if cached:
        return {"source": "cache", "data": cached}

    data = [{"title": "sample", "body": "example"}]
    set_cache("data", data)

    return {"source": "db", "data": data}
