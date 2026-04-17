import os
from urllib.parse import quote_plus

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


def build_database_url() -> str:
    db_host = os.getenv("DB_HOST", "db_server")
    db_port = os.getenv("DB_PORT", "3306")
    db_user = os.getenv("DB_USER", "app_user")
    db_password = os.getenv("DB_PASSWORD", "0269")
    db_name = os.getenv("DB_NAME", "dk_db")

    encoded_user = quote_plus(db_user)
    encoded_password = quote_plus(db_password)
    return f"mysql+pymysql://{encoded_user}:{encoded_password}@{db_host}:{db_port}/{db_name}"


DATABASE_URL = build_database_url()

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()
