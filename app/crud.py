from sqlalchemy.orm import Session
from app import models, schemas

# POST - CREANDO USUARIOS
def create_user(db: Session, user: schemas.UserBase):
    # insert into users (name, email) values (user.name, user.email)
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

# GET - OBTIENE TODOS
def get_users(db: Session):
    # select * from users
    return db.query(models.User).all() 

# GET - OBTIENE SOLO UNO
def get_user(db: Session, user_id: int):
    # select * from users where id = user_id
    return db.query(models.User).filter(models.User.id == user_id).first()

# PUT - ACTUALIZA
def update_user(db: Session, user_id: int, user: schemas.UserBase):
    # select * from users where id = user_id
    db_user = get_user(db, user_id)
    
    if not db_user:
        return None
    
    # update users set name = user.name, email = user.email where id = user_id
    db_user.name = user.name
    db_user.email = user.email
    db.commit()
    db.refresh(db_user)

    return db_user

# DELETE - ELIMINA
def delete_user(db: Session, user_id: int):
    # select * from users where id = user_id
    db_user = get_user(db, user_id)
    
    if not db_user:
        return None
    
    # delete from users where id = user_id
    db.delete(db_user)
    db.commit()

    return db_user

# VENTAS

# POST - CREANDO VENTAS
def create_venta(db: Session, venta: schemas.VentaBase):
    # insert into ventas (articulo, cantidad, precio, fecha, total)
    db_venta = models.Ventas(articulo=venta.articulo, cantidad=venta.cantidad, precio=venta.precio, fecha=venta.fecha, total=venta.total)
    db.add(db_venta)
    db.commit()
    db.refresh(db_venta)

    return db_venta

# GET - OBTIENE TODOS
def get_ventas(db: Session):
    # select * from ventas
    return db.query(models.Ventas).all() 


# GET - OBTIENE SOLO UNO
def get_venta(db: Session, venta_id: int):
    # select * from ventas where id = venta_id
    return db.query(models.Ventas).filter(models.Ventas.id == venta_id).first()

# PUT - ACTUALIZA
def update_venta(db: Session, venta_id: int, venta: schemas.VentaBase):
    db_venta = get_venta(db, venta_id)
    
    if not db_venta:
        return None
    
    # update users set name = user.name, email = user.email where id = user_id
    db_venta.name = venta.name
    db_venta.email = venta.email
    db.commit()
    db.refresh(db_venta)

    return db_venta

# DELETE - ELIMINA
def delete_venta(db: Session, venta_id: int):
    db_venta = get_venta(db, venta_id)
    
    if not db_venta:
        return None
    
    db.delete(db_venta)
    db.commit()

    return db_venta