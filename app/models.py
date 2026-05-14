from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)

class Ventas(Base):
    __tablename__ = "ventas"
    id = Column(Integer, primary_key=True, index=True)
    articulo = Column(String, index=True)
    cantidad = Column(Integer, index=True)
    precio = Column(Integer, index=True)
    fecha = Column(String, index=True)
    total = Column(Integer, index=True)