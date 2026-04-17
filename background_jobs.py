import asyncio
from etl.pipeline import run_pipeline

async def scheduler():
    while True:
        await run_pipeline()
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(scheduler())
