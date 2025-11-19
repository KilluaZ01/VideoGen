from httpx import AsyncClient
from fastapi import HTTPException

class ComfyUIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def generate_image(self, prompt: str):
        async with AsyncClient() as client:
            response = await client.post(f"{self.base_url}/generate", json={"prompt": prompt})
            if response.status_code != 200:
                raise HTTPException(status_code=response.status_code, detail=response.text)
            return response.json()

    async def check_status(self, job_id: str):
        async with AsyncClient() as client:
            response = await client.get(f"{self.base_url}/status/{job_id}")
            if response.status_code != 200:
                raise HTTPException(status_code=response.status_code, detail=response.text)
            return response.json()