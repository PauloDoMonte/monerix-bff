from dataclasses import dataclass
from typing import Any, Dict, Optional
from datetime import datetime


@dataclass
class ScreenData:
    """Entidade que representa os dados de uma tela"""
    screen_name: str
    version: str
    data: Dict[str, Any]
    last_updated: Optional[datetime] = None
    
    def __post_init__(self):
        if self.last_updated is None:
            self.last_updated = datetime.now()


@dataclass
class MicroserviceResponse:
    """Entidade que representa a resposta de um microserviço"""
    service_name: str
    endpoint: str
    data: Dict[str, Any]
    status_code: int
    response_time: float
    timestamp: datetime
    
    def __post_init__(self):
        if not hasattr(self, 'timestamp'):
            self.timestamp = datetime.now()
    
    @property
    def is_success(self) -> bool:
        return 200 <= self.status_code < 300