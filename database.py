from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLAlchemy - SessionFactory > gives session object to perform queries on the db

# sessionmaker -
SQLALCHEMY_DATABASE_URI = "sqlite:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URI,
    connect_args={"check_same_thread": False},
)

# Object of SessionFactory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# used to inform about the models
Base = declarative_base()

