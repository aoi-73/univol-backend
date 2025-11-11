from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..utils.deps import get_db, get_current_user
from ..schemas.users import UsuarioRead
from ..models.user import Usuario

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

@router.get("/me", response_model=UsuarioRead)
def me(current_user: Usuario = Depends(get_current_user)):
    return current_user

@router.get("/", response_model=list[UsuarioRead])
def list_users(db: Session = Depends(get_db)):
    users = db.query(Usuario).all()
    return users
