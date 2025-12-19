from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# CHANGE these according to your MySQL setup
DATABASE_URL = "mysql+pymysql://root:admin123@localhost/healthcare_db"


engine = create_engine(
    DATABASE_URL,
    echo=True   # shows SQL queries in terminal (good for learning)
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
