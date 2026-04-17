import asyncio
from etl.extract_api import extract_data
from etl.transform import transform_data
from etl.load import load_data

async def run_pipeline():
    data = await extract_data()

    chunk_size = 20
    tasks = []

    for i in range(0, len(data), chunk_size):
        chunk = data[i:i+chunk_size]
        transformed = transform_data(chunk)
        tasks.append(load_data(transformed))

    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(run_pipeline())
