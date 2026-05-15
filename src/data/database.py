"""
Database connection and session management for Life Harness System.
"""

import os
from pathlib import Path
from typing import Generator
from contextlib import contextmanager
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session, SessionTransaction

from src.data.models import Base


class Database:
    """Database manager for Life Harness System."""

    def __init__(self, db_path: str = "data/database.db", echo: bool = False):
        """
        Initialize database connection.

        Args:
            db_path: Path to SQLite database file
            echo: Whether to echo SQL statements
        """
        self.db_path = Path(db_path)
        self.echo = echo
        self.engine: Engine | None = None
        self.SessionLocal: sessionmaker | None = None
        self._initialized = False

    def init_db(self) -> None:
        """Initialize database engine and create tables."""
        # Ensure directory exists
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        # Create engine
        database_url = f"sqlite:///{self.db_path}"
        self.engine = create_engine(
            database_url,
            echo=self.echo,
            connect_args={"check_same_thread": False},  # Needed for SQLite
        )

        # Create session factory
        self.SessionLocal = sessionmaker(
            autocommit=False, autoflush=False, bind=self.engine
        )

        # Create tables
        Base.metadata.create_all(bind=self.engine)

        self._initialized = True

    def get_session(self) -> Session:
        """
        Get a new database session.

        Returns:
            Session: SQLAlchemy session

        Raises:
            RuntimeError: If database not initialized
        """
        if not self._initialized:
            raise RuntimeError("Database not initialized. Call init_db() first.")

        if self.SessionLocal is None:
            raise RuntimeError("Session factory not initialized.")

        return self.SessionLocal()

    @contextmanager
    def session_scope(self) -> Generator[Session, None, None]:
        """
        Provide a transactional scope around a series of operations.

        Yields:
            Session: SQLAlchemy session

        Example:
            >>> with db.session_scope() as session:
            ...     user = User(name="John")
            ...     session.add(user)
        """
        session = self.get_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    def drop_all(self) -> None:
        """Drop all tables (use with caution!)."""
        if self.engine is None:
            raise RuntimeError("Database not initialized.")

        Base.metadata.drop_all(bind=self.engine)

    def recreate_all(self) -> None:
        """Drop all tables and recreate them."""
        self.drop_all()
        Base.metadata.create_all(bind=self.engine)

    def close(self) -> None:
        """Close database connection."""
        if self.engine is not None:
            self.engine.dispose()
            self.engine = None
            self.SessionLocal = None
            self._initialized = False


# Global database instance
_db_instance: Database | None = None


def get_database(db_path: str = "data/database.db", echo: bool = False) -> Database:
    """
    Get or create the global database instance.

    Args:
        db_path: Path to SQLite database file
        echo: Whether to echo SQL statements

    Returns:
        Database: Global database instance
    """
    global _db_instance

    if _db_instance is None:
        _db_instance = Database(db_path=db_path, echo=echo)
        _db_instance.init_db()

    return _db_instance


def init_database(db_path: str = "data/database.db", echo: bool = False) -> Database:
    """
    Initialize the global database instance.

    Args:
        db_path: Path to SQLite database file
        echo: Whether to echo SQL statements

    Returns:
        Database: Initialized database instance
    """
    return get_database(db_path=db_path, echo=echo)


@contextmanager
def get_db_session() -> Generator[Session, None, None]:
    """
    Get a database session from the global database instance.

    Yields:
        Session: SQLAlchemy session

    Example:
        >>> with get_db_session() as session:
        ...     users = session.query(User).all()
    """
    db = get_database()
    with db.session_scope() as session:
        yield session
