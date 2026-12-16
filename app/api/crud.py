"""CRUD layer. Added server-side pagination and count()."""
from sqlalchemy import func, select
from app.api.models import TodoSchema
from app.db import database, todos

async def post(payload: TodoSchema):
    return await database.execute(todos.insert().values(title=payload.title, description=payload.description))

async def get(id: int):
    return await database.fetch_one(todos.select().where(id == todos.c.id))

async def get_all(limit: int = 100, offset: int = 0):
    q = todos.select().order_by(todos.c.created_date.desc(), todos.c.id.desc()).limit(limit).offset(offset)
    return await database.fetch_all(q)

async def count():
    return await database.fetch_one(select(func.count()).select_from(todos))

async def put(id: int, payload: TodoSchema):
    q = todos.update().where(id == todos.c.id).values(title=payload.title, description=payload.description).returning(todos.c.id)
    return await database.execute(q)

async def delete(id: int):
    return await database.execute(todos.delete().where(id == todos.c.id))
