from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..utils.deps import get_db, get_current_user
from ..models.postulation import Postulacion, EstadoPostulacion
from ..models.event import EventoSolidario

router = APIRouter(prefix="/postulaciones", tags=["postulaciones"])

@router.post("/", response_model=dict)
def postular(id_evento: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    evento = db.query(EventoSolidario).filter(EventoSolidario.id_evento == id_evento).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    existing = db.query(Postulacion).filter(Postulacion.id_usuario == current_user.id_usuario, Postulacion.id_evento == id_evento).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya te postulaste a este evento")
    postul = Postulacion(id_usuario=current_user.id_usuario, id_evento=id_evento)
    db.add(postul)
    db.commit()
    db.refresh(postul)
    return {"message": "Postulación creada", "id_postulacion": postul.id_postulacion}

@router.get("/mis", response_model=list)
def mis_postulaciones(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return db.query(Postulacion).filter(Postulacion.id_usuario == current_user.id_usuario).all()

@router.post("/{id_postulacion}/decidir")
def decidir_postulacion(id_postulacion: int, decision: str, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    postul = db.query(Postulacion).filter(Postulacion.id_postulacion == id_postulacion).first()
    if not postul:
        raise HTTPException(status_code=404, detail="Postulación no encontrada")
    evento = db.query(EventoSolidario).filter(EventoSolidario.id_evento == postul.id_evento).first()
    # verificar que current_user es dueño de la organización del evento
    if evento is None:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    # (buscar org y comparar id_usuario)
    from ..models.organization import Organizacion
    org = db.query(Organizacion).filter(Organizacion.id_organizacion == evento.id_organizacion).first()
    if org.id_usuario != current_user.id_usuario:
        raise HTTPException(status_code=403, detail="No autorizado")
    if decision.upper() not in ("ACEPTADO","RECHAZADO"):
        raise HTTPException(status_code=400, detail="Decision inválida")
    postul.estado = decision.upper()
    db.commit()
    return {"message": "Decisión registrada", "estado": postul.estado}
