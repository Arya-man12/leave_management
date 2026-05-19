from typing import List, Any
from pydantic import BaseModel


class PaginationParams(BaseModel):
    page: int = 1
    size: int = 10


def paginate(data: List[Any], page: int, size: int) -> dict:
    total = len(data)
    offset = (page - 1) * size
    items = data[offset: offset + size]
    return {
        "total": total,
        "page": page,
        "size": size,
        "items": items,
    }
