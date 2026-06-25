from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, EmailStr
from app.database import get_db
from app.models.usuario import Usuario
from app.security import pwd_context, criar_token_acesso

router = APIRouter(prefix="/api/auth", tags=["Autenticação"])

class LoginRequest(BaseModel):
    username: EmailStr
    password: str

class LoginResponse(BaseModel):
    token: str
    username: str
    papel: str

@router.post("/login", response_model=LoginResponse)
async def login(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    query = select(Usuario).where(Usuario.username == req.username)
    result = await db.execute(query)
    usuario = result.scalar_one_or_none()

    if not usuario or not pwd_context.verify(req.password, usuario.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos."
        )

    token = criar_token_acesso({"sub": usuario.username})

    return LoginResponse(
        token=token,
        username=usuario.username,
        papel=usuario.papel
    )
