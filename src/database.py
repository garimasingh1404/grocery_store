from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlmodel import SQLModel
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

DATABASE_URL = os.getenv("DB_URL")

print("db_url", DATABASE_URL)  

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=0,
    pool_recycle=1800,
    pool_pre_ping=True
)

# Create Base with shared metadata for compatibility
Base = declarative_base(metadata=SQLModel.metadata)

# Async session factory
async_session = sessionmaker(
    engine, class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False
)

# Create tables if not exist
async def init_db():
    async with engine.begin() as conn:
        # This will create tables for both SQLModel and Base (since they share metadata)
        await conn.run_sync(SQLModel.metadata.create_all)

# Provide session to routes
async def get_session() -> AsyncSession:
    async with async_session() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()



