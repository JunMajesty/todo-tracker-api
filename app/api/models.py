"""Schemas forked from https://github.com/lymanny/FastAPI-CRUD-Todo."""
from datetime import datetime
from pydantic import BaseModel, Field

class TodoSchema(BaseModel):
    title: str = Field(..., max_length=255)
    description: str = Field(..., max_length=255)

class TodoDB(TodoSchema):
    id: int
    created_date: datetime | None = None
