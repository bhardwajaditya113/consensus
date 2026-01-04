"""
Enterprise-Grade Database Configuration
PostgreSQL with connection pooling, read replicas, and optimization
"""

import os
from sqlalchemy import create_engine, pool
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
import psycopg2
from psycopg2 import pool as pg_pool

# Database URLs
POSTGRESQL_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:password@localhost:5432/consensus_db"
)

# Read replica URL (for scaling reads)
POSTGRESQL_READ_REPLICA = os.getenv(
    "DATABASE_READ_REPLICA_URL",
    POSTGRESQL_URL  # Fallback to main if no replica
)

# SQLite fallback (for development)
SQLITE_URL = "sqlite:///./global_people.db"

# Determine which database to use
USE_POSTGRESQL = os.getenv("USE_POSTGRESQL", "false").lower() == "true"

if USE_POSTGRESQL:
    # PostgreSQL with connection pooling
    engine = create_engine(
        POSTGRESQL_URL,
        poolclass=pool.QueuePool,
        pool_size=20,  # Connection pool size
        max_overflow=40,  # Max overflow connections
        pool_pre_ping=True,  # Verify connections before using
        pool_recycle=3600,  # Recycle connections after 1 hour
        echo=False  # Set to True for SQL logging
    )
    
    # Read replica engine (for read-heavy operations)
    read_engine = create_engine(
        POSTGRESQL_READ_REPLICA,
        poolclass=pool.QueuePool,
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True,
        pool_recycle=3600,
        echo=False
    )
else:
    # SQLite for development
    engine = create_engine(
        SQLITE_URL,
        connect_args={"check_same_thread": False},
        echo=False
    )
    read_engine = engine

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
ReadSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=read_engine)

Base = declarative_base()

@contextmanager
def get_db():
    """Get database session (write operations)"""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

@contextmanager
def get_read_db():
    """Get database session (read operations - uses replica if available)"""
    db = ReadSessionLocal()
    try:
        yield db
    finally:
        db.close()

# Connection pool for raw SQL (PostgreSQL)
pg_pool_instance = None

def init_pg_pool():
    """Initialize PostgreSQL connection pool"""
    global pg_pool_instance
    if USE_POSTGRESQL and not pg_pool_instance:
        try:
            pg_pool_instance = pg_pool.ThreadedConnectionPool(
                minconn=5,
                maxconn=20,
                dsn=POSTGRESQL_URL
            )
        except Exception as e:
            print(f"Warning: Could not create PostgreSQL pool: {e}")
            pg_pool_instance = None

def get_pg_connection():
    """Get PostgreSQL connection from pool"""
    if pg_pool_instance:
        return pg_pool_instance.getconn()
    return None

def return_pg_connection(conn):
    """Return connection to pool"""
    if pg_pool_instance and conn:
        pg_pool_instance.putconn(conn)

# Database indexes (for performance)
INDEXES = [
    # Profiles table indexes
    "CREATE INDEX IF NOT EXISTS idx_profiles_country ON profiles(country)",
    "CREATE INDEX IF NOT EXISTS idx_profiles_email ON profiles(email)",
    "CREATE INDEX IF NOT EXISTS idx_profiles_linkedin ON profiles(linkedin_url)",
    "CREATE INDEX IF NOT EXISTS idx_profiles_investor ON profiles(is_investor)",
    "CREATE INDEX IF NOT EXISTS idx_profiles_company ON profiles(company)",
    "CREATE INDEX IF NOT EXISTS idx_profiles_name ON profiles(full_name)",
    
    # Companies table indexes
    "CREATE INDEX IF NOT EXISTS idx_companies_country ON companies(country)",
    "CREATE INDEX IF NOT EXISTS idx_companies_industry ON companies(industry)",
    "CREATE INDEX IF NOT EXISTS idx_companies_name ON companies(name)",
    
    # Full-text search indexes (PostgreSQL)
    "CREATE INDEX IF NOT EXISTS idx_profiles_fts ON profiles USING gin(to_tsvector('english', full_name || ' ' || COALESCE(email, '') || ' ' || COALESCE(company, '')))" if USE_POSTGRESQL else None,
]

def create_indexes():
    """Create database indexes for performance"""
    with get_db() as db:
        for index_sql in INDEXES:
            if index_sql:
                try:
                    db.execute(index_sql)
                except Exception as e:
                    print(f"Warning: Could not create index: {e}")

# Initialize on import
if USE_POSTGRESQL:
    init_pg_pool()



