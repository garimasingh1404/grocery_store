import asyncio
import os
from sqlalchemy.ext.asyncio import create_async_engine
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DB_URL")

async def check():
    with open("db_check.log", "w") as f:
        f.write(f"Checking connection to: {DATABASE_URL}\n")
        try:
            engine = create_async_engine(DATABASE_URL)
            async with engine.begin() as conn:
                await conn.run_sync(lambda x: print("Connection successful!"))
            f.write("Connection successful!\n")
        except Exception as e:
            f.write(f"Connection failed: {e}\n")

if __name__ == "__main__":
    asyncio.run(check())
