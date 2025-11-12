from sqlalchemy.orm import Session
from . import models, schemas

def create_request(db: Session, req: schemas.RequestCreate):
    db_req = models.Request(**req.dict())
    db.add(db_req)
    db.commit()
    db.refresh(db_req)
    return db_req

def get_requests(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Request).order_by(models.Request.created_at.desc()).offset(skip).limit(limit).all()

def mark_processed(db: Session, req_id: int, pdf_path: str = None):
    req = db.query(models.Request).filter(models.Request.id == req_id).first()
    if not req:
        return None
    req.processed = True
    if pdf_path:
        req.pdf_path = pdf_path
    db.commit()
    db.refresh(req)
    return req
