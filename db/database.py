# built-in
import ssl
from urllib.parse import urlparse, parse_qs

# custom modules
from config_utils.Secret import secret
from db.schemas.base_schema import Base

# pkgs
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from sqlalchemy.pool import QueuePool
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.exc import OperationalError, InterfaceError

# const vars
DB_URL = secret.DB_URL
parsed = urlparse(DB_URL)
clean_url = f'postgresql+asyncpg://{parsed.username}:{parsed.password}@{parsed.hostname}:{parsed.port or 5432}{parsed.path}'

ssl_context = ssl.create_default_context()

engine = create_async_engine(
    clean_url,
    connect_args={'ssl': ssl_context},
    pool_pre_ping=True
)

DBSession = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def init_db():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print('Connected to remote Neon DB.')

    except (OperationalError, InterfaceError, OSError) as e:
        print(f'Remote Neon DB unreachable on startup, retrying on next request...\n{e}')


class DBHandler:
    pass

