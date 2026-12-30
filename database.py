from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://demoevenproject_user:DrOMviIx929BBatL2TAJcxUysWpTzSg3@dpg-dcqg08tckfvc73bvrbn0-a.oregon-postgres.render.com/demoevenproject"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()