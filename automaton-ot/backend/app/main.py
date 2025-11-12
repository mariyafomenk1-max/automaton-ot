from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine
from .utils_pdf import generate_pdf
from .utils_email import send_notification_new_request
import os

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='Automat-OT MVP')
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv('FRONTEND_ORIGIN', '*')],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/api/requests', response_model=schemas.RequestOut)
def submit_request(req: schemas.RequestCreate, db: Session = Depends(get_db)):
    db_req = crud.create_request(db, req)
    pdf_path = generate_pdf(db_req)
    crud.mark_processed(db, db_req.id, pdf_path=pdf_path)
    send_notification_new_request(db_req)
    return db_req

@app.get('/api/requests', response_model=list[schemas.RequestOut])
def list_requests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_requests(db, skip=skip, limit=limit)

@app.post('/api/requests/{req_id}/pdf')
def regen_pdf(req_id: int, db: Session = Depends(get_db)):
    req = db.query(models.Request).filter(models.Request.id == req_id).first()
    if not req:
        raise HTTPException(404, 'Not found')
    pdf_path = generate_pdf(req)
    crud.mark_processed(db, req_id, pdf_path=pdf_path)
    return {'pdf_path': pdf_path}
