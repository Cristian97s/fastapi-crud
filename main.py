from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# GET
@app.get("/")
def root ():
    return {"message": "API EN FUNCIONAMIENTO"}

# POST
@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserBase, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

# GET
@app.get("/users/")
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

# GET
@app.get("/users/{user_id}", response_model=schemas.UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# PUT
@app.put("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(user_id: int, user: schemas.UserBase, db: Session = Depends(get_db)):
    return crud.update_user(db, user_id, user)

# DELETE
@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return crud.delete_user(db, user_id)

# VENTAS

# POST
@app.post("/ventas/", response_model=schemas.VentaResponse)
def create_venta(venta: schemas.VentaBase, db: Session = Depends(get_db)):
    return crud.create_venta(db, venta)

# GET
@app.get("/ventas/")
def get_ventas(db: Session = Depends(get_db)):
    return crud.get_ventas(db)

# GET
@app.get("/ventas/{venta_id}", response_model=schemas.VentaResponse)
def get_venta(venta_id: int, db: Session = Depends(get_db)):
    venta = crud.get_venta(db, venta_id)
    if venta is None:
        raise HTTPException(status_code=404, detail="Venta not found")
    return venta   

# PUT
@app.put("/ventas/{venta_id}", response_model=schemas.VentaResponse)
def update_venta(venta_id: int, venta: schemas.VentaBase, db: Session = Depends(get_db)):
    return crud.update_venta(db, venta_id, venta)

# DELETE
@app.delete("/ventas/{venta_id}")
def delete_venta(venta_id: int, db: Session = Depends(get_db)):
    return crud.delete_venta(db, venta_id)  