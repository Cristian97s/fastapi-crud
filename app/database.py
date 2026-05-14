from sqlalchemy import create_engine #para conexion con la base
from sqlalchemy.orm import declarative_base #SQLite Modelos
from sqlalchemy.orm import sessionmaker #sessiones

DATABASE_URL = "sqlite:///./test.db"
# Postgresql
# DATABASE_URL = "postgresql://user:password@postgresserver/db"

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False} # solo SQLite
    )

SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine
    )

Base = declarative_base()