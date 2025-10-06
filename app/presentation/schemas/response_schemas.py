from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime


class ScreenResponseSchema(BaseModel):
    """Schema de resposta para dados de tela"""
    screen_name: str = Field(..., description="Nome da tela")
    version: str = Field(..., description="Versão da tela")
    data: Dict[str, Any] = Field(..., description="Dados da tela")
    last_updated: Optional[datetime] = Field(None, description="Última atualização")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ErrorResponseSchema(BaseModel):
    """Schema de resposta para erros"""
    error: str = Field(..., description="Mensagem de erro")
    detail: Optional[str] = Field(None, description="Detalhes do erro")
    status_code: int = Field(..., description="Código de status HTTP")


class HealthCheckResponseSchema(BaseModel):
    """Schema de resposta para health check"""
    status: str = Field(..., description="Status da aplicação")
    microservice_healthy: bool = Field(..., description="Status do microserviço")
    timestamp: datetime = Field(..., description="Timestamp da verificação")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }