from typing import Optional, Type, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel
from .response import PaginatedResponse

def paginate_query(
    db: Session,
    model: Type[Any],
    schema: Type[BaseModel],
    offset: int = 0,
    limit: int = 10,
    filters: Optional[list] = None,
    order_by: Any = None
) -> PaginatedResponse:

    query = db.query(model)

    if filters:
        for f in filters:
            query = query.filter(f)

    if order_by:
        query = query.order_by(order_by)

    total_count = query.with_entities(func.count()).scalar()

    items = query.offset(offset).limit(limit).all()

    return PaginatedResponse[schema](
        total_count=total_count,
        offset=offset,
        limit=limit,
        items=items
    )
