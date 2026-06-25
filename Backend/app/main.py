from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth_router, produto_router, pedido_router

app = FastAPI(title="TecLoja 02 API", version="1.0.0")

# Lista de domínios permitidos (CORS Origin whitelist)
origins = [
    "http://localhost:5173",       # Porta padrão do Vite local
    "http://localhost:3000",
    "https://tecloja-vue.netlify.app"  # Link de produção da SPA Netlify
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os verbos (GET, POST, PUT, DELETE, OPTIONS)
    allow_headers=["*"],  # Permite todos os cabeçalhos (incluindo Authorization)
)

# Acoplamento dos Roteadores REST
app.include_router(auth_router.router)
app.include_router(produto_router.router)
app.include_router(pedido_router.router)

@app.get("/")
async def root():
    return {"status": "TecLoja 02 API rodando perfeitamente de forma assíncrona!"}
