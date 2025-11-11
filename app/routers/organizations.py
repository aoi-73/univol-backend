from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..utils.deps import get_db, get_current_user
from ..models.organization import Organizacion
from ..schemas.users import UsuarioRead
from ..schemas.event import EventoRead

router = APIRouter(prefix="/organizaciones", tags=["organizaciones"])

@router.post("/")
def create_org(payload: dict, db: Session = Depends(get_db), current_user: UsuarioRead = Depends(get_current_user)):
    # payload debe contener nombre_org y opcionales
    org = Organizacion(id_usuario=current_user.id_usuario, **payload)
    db.add(org)
    db.commit()
    db.refresh(org)
    return org

@router.get("/")
def list_orgs(db: Session = Depends(get_db)):
    return db.query(Organizacion).all()
