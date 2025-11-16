#Typed HTTP client for the November7 public API.

#Encapsulating outbound HTTP calls behind a client 

from typing import Optional,List

import httpx
from httpx import HTTPStatusError

from app.core.config import settings
from app.schemas.november7 import PaginatedMessages


class November7Client:
    """Client wrapper around the November7 API."""

    def __init__(self, base_url: str | None = None, timeout= 5.0) -> None:
        self._base_url = base_url or settings.NOVEMBER7_BASE_URL
        self._timeout = timeout
        
    async def get_messages(self, skip: int = 0, limit: int = 100) -> PaginatedMessages:
        #Fetch a page of messages from /message api 
        url = f"{self._base_url}/messages/"
        async with httpx.AsyncClient(timeout = self._timeout) as c:
            response = await c.get(url, params = {"skip": skip, "limit":limit})
            response.raise_for_status()
        raw = response.json()
        return PaginatedMessages(**raw)
    
    async def get_all_messages(self, page_size: int = 100, max_pages: int = 50):
        from app.schemas.november7 import Message 
        items: list[Message] = []
        skip = 0
        
        for _ in range(max_pages):
            try:
                page = await self.get_messages(skip=skip, limit=page_size)
            except HTTPStatusError as exc:
                if exc.response.status_code in (400, 404, 405):
                    break
                raise
            items.extend(page.items)
            
            if len(items) >= page.total or not page.items:
                break
            skip += page_size
        
        return items
        
        
        
        
