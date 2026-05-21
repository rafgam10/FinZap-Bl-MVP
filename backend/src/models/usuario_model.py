from sqlalchemy import Column, String, Integer, DateTime, Boolean
from datetime import datetime

from src.settings.extensions import db

class Usuario(db.Model):
    
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    senha = Column(String(255), nullable=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
    
    ativo = Column(Boolean, default=True)
    
    
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha