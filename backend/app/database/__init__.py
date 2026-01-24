from sqlalchemy import MetaData, text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.config import database as cfg
from app.config import DEBUG
from app.database.base import Base


DATABASE_URL = f"postgresql+asyncpg://{cfg.DB_USER}:{cfg.DB_PASSWORD}@{cfg.DB_HOST}:{cfg.DB_PORT}/{cfg.DB_NAME}"

ENGINE = create_async_engine(DATABASE_URL, future=True, echo=DEBUG)

AsyncSessionLocal = async_sessionmaker(
    bind=ENGINE,
    expire_on_commit=False,
    class_=AsyncSession,
    autoflush=False
)

SCHEMA_NAME = cfg.DB_SCHEMA
metadata = MetaData(schema=SCHEMA_NAME)

async def get_session():
    async with AsyncSessionLocal() as session:
        yield session

async def init_db():
    import app.models
    try:
        async with ENGINE.begin() as conn:
            if SCHEMA_NAME != "public":
                await conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA_NAME}"))
            await conn.run_sync(Base.metadata.create_all)
            
        # async with AsyncSessionLocal() as session:
        #     pass
    except Exception:
        raise
