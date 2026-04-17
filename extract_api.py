import aiohttp

API_URL = "https://jsonplaceholder.typicode.com/posts"

async def extract_data():
    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL) as response:
            return await response.json()
