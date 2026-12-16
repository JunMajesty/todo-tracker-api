"""DB layer forked from https://github.com/lymanny/FastAPI-CRUD-Todo.

Upstream author: lymanny. License: MIT (see LICENSE).
Upstream used SQLite via custom DB class, no pagination, no tests; this fork uses
SQLite + aiosqlite so it runs locally with no external dependencies.
"""
import os
from databases import Database
from sqlalchemy import Column, DateTime, Index, Integer, MetaData, String, Table, create_engine, func

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
database = Database(DATABASE_URL)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()

todos = Table(
    "todos", metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String(255), nullable=False),
    Column("description", String(255), nullable=False),
    Column("created_date", DateTime, default=func.now(), nullable=False),
    Index("ix_todos_created_date", "created_date"),
)
