from datetime import datetime, timedelta
from typing import List
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.config import settings
from app.database import get_db
from app.models.usuario import Usuario

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

# Cria token Bearer expirável
def criar_token_acesso(data: dict) -> str:
    dados_token = data.copy()
    expira = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    dados_token.update({"exp": expira})
    return jwt.encode(dados_token, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

# Injetado nos endpoints protegidos para ler e validar o JWT
async def obter_usuario_logado(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
) -> Usuario:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas ou token expirado.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    query = select(Usuario).where(Usuario.username == username)
    result = await db.execute(query)
    usuario = result.scalar_one_or_none()
    if usuario is None:
        raise credentials_exception
    return usuario

# Filtro de privilégio para rotas Admin
class RoleRequired:
    def __init__(self, papeis_permitidos: List[str]):
        self.papeis_permitidos = papeis_permitidos

    def __call__(self, usuario: Usuario = Depends(obter_usuario_logado)):
        if usuario.papel not in self.papeis_permitidos:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Acesso negado. Nível de privilégio insuficiente."
            )
        return usuario
