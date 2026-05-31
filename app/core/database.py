from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

# The engine manages the connection pool to PostgreSQL.
# pool_pre_ping checks a connection is alive before using it (avoids stale conns).
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.DEBUG,  # log SQL when DEBUG=true
)

# SessionLocal is a factory; call it to get a new DB session per request.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Base class all ORM models inherit from."""
    pass


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency that provides a DB session and closes it after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_all_tables() -> None:
    """Utility to create all tables in the database based on ORM models."""
    from app import models  # Import models to register them with SQLAlchemy's metadata
    Base.metadata.create_all(bind=engine)
