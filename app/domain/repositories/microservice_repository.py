from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from ..entities.screen import MicroserviceResponse


class MicroserviceRepository(ABC):
    """Interface abstrata para comunicação com microserviços"""
    
    @abstractmethod
    async def get_data(
        self, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> MicroserviceResponse:
        """Busca dados de um endpoint específico do microserviço"""
        pass
    
    @abstractmethod
    async def post_data(
        self, 
        endpoint: str, 
        data: Dict[str, Any],
        headers: Optional[Dict[str, str]] = None
    ) -> MicroserviceResponse:
        """Envia dados para um endpoint específico do microserviço"""
        pass
    
    @abstractmethod
    async def health_check(self) -> bool:
        """Verifica se o microserviço está saudável"""
        pass