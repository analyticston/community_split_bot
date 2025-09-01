import os
from dotenv import load_dotenv

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from database.models import Base

load_dotenv()
engine = create_async_engine(url=os.getenv("SQLITE_URL"))
async_session = async_sessionmaker(engine)


async def start_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
