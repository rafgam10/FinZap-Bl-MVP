from pydantic import BaseModel, EmailStr, Field

class RequestUsuario(BaseModel):
    
    nome: str
    email: EmailStr = Field(min_length=5, max_length=255)
    senha: str = Field(min_length=6, max_length=255)
    
    
class ResponseUsuarioSchema(BaseModel):
    
    nome: str
    email: str
    senha: str
    ativo: bool