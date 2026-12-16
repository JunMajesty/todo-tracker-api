"""Routes. Paths match upstream; pagination added."""
from typing import List
from fastapi import APIRouter, HTTPException, Path, Query
from app.api import crud
from app.api.models import TodoDB, TodoSchema

router = APIRouter()

@router.post("/", response_model=TodoDB, status_code=201)
async def create(payload: TodoSchema):
    iid = await crud.post(payload)
    return {"id": iid, "title": payload.title, "description": payload.description}

@router.get("/", response_model=List[TodoDB])
async def read_all(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0)):
    return await crud.get_all(limit, offset)

@router.get("/meta/count")
async def item_count():
    row = await crud.count()
    return {"count": row[0] if row else 0}

@router.get("/{id}/", response_model=TodoDB)
async def read(id: int = Path(..., gt=0)):
    item = await crud.get(id)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item

@router.put("/{id}/", response_model=TodoDB)
async def update(payload: TodoSchema, id: int = Path(..., gt=0)):
    if not await crud.get(id):
        raise HTTPException(status_code=404, detail="Not found")
    await crud.put(id, payload)
    return {"id": id, "title": payload.title, "description": payload.description}

@router.delete("/{id}/", response_model=TodoDB)
async def remove(id: int = Path(..., gt=0)):
    item = await crud.get(id)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    await crud.delete(id)
    return item
