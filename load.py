from app.database import AsyncSessionLocal
from app.models import DataRecord

async def load_data(data):
    async with AsyncSessionLocal() as session:
        for item in data:
            record = DataRecord(title=item["title"], body=item["body"])
            session.add(record)
        await session.commit()
