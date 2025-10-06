import httpx
import time
from typing import Dict, Any, Optional
from datetime import datetime

from ...domain.repositories.microservice_repository import MicroserviceRepository
from ...domain.entities.screen import MicroserviceResponse
from ..settings.config import settings


class HttpMicroserviceRepository(MicroserviceRepository):
    """Implementação do repositório de microserviços usando HTTP"""
    
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or settings.microservice_base_url
        self.timeout = settings.microservice_timeout
        self.retry_attempts = settings.microservice_retry_attempts
    
    async def get_data(
        self, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> MicroserviceResponse:
        """Busca dados via GET request"""
        return await self._make_request("GET", endpoint, params=params, headers=headers)
    
    async def post_data(
        self, 
        endpoint: str, 
        data: Dict[str, Any],
        headers: Optional[Dict[str, str]] = None
    ) -> MicroserviceResponse:
        """Envia dados via POST request"""
        return await self._make_request("POST", endpoint, json=data, headers=headers)
    
    async def health_check(self) -> bool:
        """Verifica se o microserviço está saudável"""
        try:
            response = await self._make_request("GET", "/health")
            return response.is_success
        except Exception:
            return False
    
    async def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        **kwargs
    ) -> MicroserviceResponse:
        """Faz a requisição HTTP com retry"""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        
        for attempt in range(self.retry_attempts):
            try:
                start_time = time.time()
                
                async with httpx.AsyncClient() as client:
                    response = await client.request(
                        method=method,
                        url=url,
                        timeout=self.timeout,
                        **kwargs
                    )
                
                response_time = time.time() - start_time
                
                return MicroserviceResponse(
                    service_name="main_microservice",
                    endpoint=endpoint,
                    data=response.json() if response.content else {},
                    status_code=response.status_code,
                    response_time=response_time,
                    timestamp=datetime.now()
                )
                
            except httpx.TimeoutException:
                if attempt == self.retry_attempts - 1:
                    return MicroserviceResponse(
                        service_name="main_microservice",
                        endpoint=endpoint,
                        data={"error": "Request timeout"},
                        status_code=408,
                        response_time=self.timeout,
                        timestamp=datetime.now()
                    )
            except Exception as e:
                if attempt == self.retry_attempts - 1:
                    return MicroserviceResponse(
                        service_name="main_microservice",
                        endpoint=endpoint,
                        data={"error": str(e)},
                        status_code=500,
                        response_time=0.0,
                        timestamp=datetime.now()
                    )
        
        # Fallback (não deveria chegar aqui)
        return MicroserviceResponse(
            service_name="main_microservice",
            endpoint=endpoint,
            data={"error": "Unknown error"},
            status_code=500,
            response_time=0.0,
            timestamp=datetime.now()
        )