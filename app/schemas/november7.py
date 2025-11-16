"""Pydantic models mirroring November7 API schemas.

These are kept separate from internal domain models so you can evolve your
domain without being tightly coupled to the upstream API shape.
"""

from typing import List

from pydantic import BaseModel


class Message(BaseModel):
    id: str
    user_id: str
    user_name: str
    timestamp: str
    message: str


class PaginatedMessages(BaseModel):
    total: int
    items: List[Message]
