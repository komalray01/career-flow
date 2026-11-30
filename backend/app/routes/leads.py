from typing import List

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import HotLead
from ..schemas import HotLeadCreate, HotLeadOut

router = APIRouter(prefix="/api/leads", tags=["Hot Leads"])


@router.get("", response_model=List[HotLeadOut])
def list_leads(db: Session = Depends(get_db)):
    return db.query(HotLead).order_by(HotLead.id).all()


@router.post("", response_model=HotLeadOut, status_code=201)
def create_lead(payload: HotLeadCreate, db: Session = Depends(get_db)):
    obj = HotLead(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{lead_id}", status_code=204)
def delete_lead(lead_id: int, db: Session = Depends(get_db)):
    obj = db.get(HotLead, lead_id)
    if obj is None:
        raise HTTPException(status_code=404, detail="Lead not found")
    db.delete(obj)
    db.commit()
    return Response(status_code=204)