from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..schemas.users import UsuarioCreate, Token, UsuarioRead
from ..models.user import Usuario
from ..utils.security import hash_password, verify_password, create_access_token
from ..utils.deps import get_db

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UsuarioRead)
def register(payload: UsuarioCreate, db: Session = Depends(get_db)):
    existing = db.query(Usuario).filter(Usuario.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email ya registrado")
    user = Usuario(
        nombre=payload.nombre,
        apellido=payload.apellido,
        email=payload.email,
        password_hash=hash_password(payload.password),
        tipo=payload.tipo
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(form_data: UsuarioCreate, db: Session = Depends(get_db)):
    # Nota: para simplificar usamos el mismo schema; en producción usar OAuth2PasswordRequestForm
    user = db.query(Usuario).filter(Usuario.email == form_data.email).first()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
    token = create_access_token(subject=str(user.id_usuario))
    return {"access_token": token, "token_type": "bearer"}
