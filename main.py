from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db

models.base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/trf/", response_model=schemas.trf_res, status_code=status.HTTP_201_CREATED)
def add_trf(req: schemas.trf_req, db: Session = Depends(get_db)):
    obj = models.trf(**req.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@app.get("/trf/", response_model=List[schemas.trf_res])
def get_all(db: Session = Depends(get_db)):
    return db.query(models.trf).all()

@app.get("/trf/{id}", response_model=schemas.trf_res)
def get_id(id: int, db: Session = Depends(get_db)):
    res = db.query(models.trf).filter(models.trf.id == id).first()
    if not res:
        raise HTTPException(status_code=404, detail="n/f")
    return res

@app.put("/trf/{id}", response_model=schemas.trf_res)
def up_trf(id: int, req: schemas.trf_req, db: Session = Depends(get_db)):
    qry = db.query(models.trf).filter(models.trf.id == id)
    obj = qry.first()
    if not obj:
        raise HTTPException(status_code=404, detail="n/f")
    qry.update(req.model_dump(), synchronize_session=False)
    db.commit()
    db.refresh(obj)
    return obj

@app.delete("/trf/{id}", status_code=status.HTTP_204_NO_CONTENT)
def del_trf(id: int, db: Session = Depends(get_db)):
    res = db.query(models.trf).filter(models.trf.id == id).first()
    if not res:
        raise HTTPException(status_code=404, detail="n/f")
    db.delete(res)
    db.commit()
    return None