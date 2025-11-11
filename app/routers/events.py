from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..utils.deps import get_db, get_current_user
from ..schemas.event import EventoCreate, EventoRead
from ..models.event import EventoSolidario
from ..models.organization import Organizacion

router = APIRouter(prefix="/eventos", tags=["eventos"])

@router.post("/", response_model=EventoRead)
def create_evento(payload: EventoCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    # Validar que current_user sea administrador de la organización indicada
    org = db.query(Organizacion).filter(Organizacion.id_organizacion == payload.id_organizacion).first()
    if not org:
        raise HTTPException(status_code=404, detail="Organización no encontrada")
    if org.id_usuario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="No autorizado para crear eventos para esta organización")
    evento = EventoSolidario(**payload.dict())
    db.add(evento)
    db.commit()
    db.refresh(evento)
    return evento

@router.get("/", response_model=list[EventoRead])
def list_eventos(db: Session = Depends(get_db)):
    return db.query(EventoSolidario).filter(EventoSolidario.estado == "ACTIVO").all()

@router.get("/{evento_id}", response_model=EventoRead)
def get_evento(evento_id: int, db: Session = Depends(get_db)):
    evento = db.query(EventoSolidario).filter(EventoSolidario.id_evento == evento_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return evento
