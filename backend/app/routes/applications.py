from typing import List

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Application
from ..schemas import ApplicationCreate, ApplicationOut, StatusUpdate

router = APIRouter(prefix="/api/applications", tags=["Applications"])


def _get_or_404(db: Session, app_id: int) -> Application:
    obj = db.get(Application, app_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return obj


@router.get("", response_model=List[ApplicationOut])
def list_applications(db: Session = Depends(get_db)):
    return db.query(Application).order_by(Application.date_applied.desc(), Application.id.desc()).all()


@router.post("", response_model=ApplicationOut, status_code=201)
def create_application(payload: ApplicationCreate, db: Session = Depends(get_db)):
    obj = Application(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.put("/{app_id}", response_model=ApplicationOut)
def update_application(app_id: int, payload: ApplicationCreate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, app_id)
    for key, value in payload.model_dump().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


@router.put("/{app_id}/status", response_model=ApplicationOut)
def update_status(app_id: int, payload: StatusUpdate, db: Session = Depends(get_db)):
    """Called when a card is dragged to another Kanban column."""
    obj = _get_or_404(db, app_id)
    obj.status = payload.status
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{app_id}", status_code=204)
def delete_application(app_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, app_id)
    db.delete(obj)
    db.commit()
    return Response(status_code=204)