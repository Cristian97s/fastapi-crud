from pydantic import BaseModel

class UserBase(BaseModel):
    name: str
    email: str

class UserResponse(UserBase):
    id: int
    name: str
    email: str

    # ORM
    class Confing:
        from_attributes = True

# Ventas
class VentaBase(BaseModel):
    articulo: str
    cantidad: int
    precio: int
    fecha: str
    total: int

class VentaResponse(VentaBase):
    id: int