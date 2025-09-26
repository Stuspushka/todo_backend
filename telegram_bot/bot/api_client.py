import aiohttp
import os
from typing import Optional, Dict

class APIClient:
    def __init__(self):
        self.base_url = os.getenv('DJANGO_API_URL', 'http://django:8000/api')
        self.session = None
    
    async def _get_session(self):
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None):
        session = await self._get_session()
        url = f"{self.base_url}{endpoint}"
        
        try:
            async with session.request(method, url, json=data) as response:
                if response.status in [200, 201]:
                    return await response.json()
                return None
        except Exception:
            return None
    
    async def get_or_create_user(self, telegram_id: int, username: str, first_name: str):
        user_data = {
            'telegram_id': telegram_id,
            'username': username or f"user_{telegram_id}",
            'first_name': first_name or 'User',
        }
        return await self._make_request('POST', '/users/telegram-auth/', user_data)
    
    async def get_tasks(self, telegram_id: int):
        return await self._make_request('GET', f'/tasks/?telegram_id={telegram_id}')
    
    async def create_task(self, task_data: Dict):
        return await self._make_request('POST', '/tasks/', task_data)
    
    async def get_categories(self, telegram_id: int):
        return await self._make_request('GET', f'/categories/?telegram_id={telegram_id}')
    
    async def close(self):
        if self.session:
            await self.session.close()
