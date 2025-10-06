from typing import Dict, Any, Optional
from ..entities.screen import ScreenData
from ..repositories.microservice_repository import MicroserviceRepository
from .version_manager import ScreenVersionManager


class ScreenUseCase:
    """Caso de uso para montar dados de telas"""
    
    def __init__(self, microservice_repository: MicroserviceRepository):
        self.microservice_repository = microservice_repository
        self.version_manager = ScreenVersionManager()
    
    async def get_home_data(self, version: str = "v1", user_id: Optional[str] = None) -> ScreenData:
        """Monta dados da tela home"""
        params = {"version": version}
        if user_id:
            params["user_id"] = user_id
            
        response = await self.microservice_repository.get_data("/home", params)
        
        if not response.is_success:
            raise Exception(f"Erro ao buscar dados da home: {response.status_code}")
        
        # Transformar dados de acordo com a versão
        transformed_data = self.version_manager.transform_data("home", version, response.data)
        
        return ScreenData(
            screen_name="home",
            version=version,
            data=transformed_data
        )
    
    async def get_dashboard_data(self, version: str = "v1", user_id: Optional[str] = None) -> ScreenData:
        """Monta dados da tela dashboard"""
        params = {"version": version}
        if user_id:
            params["user_id"] = user_id
            
        response = await self.microservice_repository.get_data("/dashboard", params)
        
        if not response.is_success:
            raise Exception(f"Erro ao buscar dados do dashboard: {response.status_code}")
        
        return ScreenData(
            screen_name="dashboard",
            version=version,
            data=response.data
        )
    
    async def get_receitas_data(self, version: str = "v1", user_id: Optional[str] = None) -> ScreenData:
        """Monta dados da tela receitas"""
        params = {"version": version}
        if user_id:
            params["user_id"] = user_id
            
        response = await self.microservice_repository.get_data("/receitas", params)
        
        if not response.is_success:
            raise Exception(f"Erro ao buscar dados das receitas: {response.status_code}")
        
        return ScreenData(
            screen_name="receitas",
            version=version,
            data=response.data
        )
    
    async def get_despesas_data(self, version: str = "v1", user_id: Optional[str] = None) -> ScreenData:
        """Monta dados da tela despesas"""
        params = {"version": version}
        if user_id:
            params["user_id"] = user_id
            
        response = await self.microservice_repository.get_data("/despesas", params)
        
        if not response.is_success:
            raise Exception(f"Erro ao buscar dados das despesas: {response.status_code}")
        
        return ScreenData(
            screen_name="despesas",
            version=version,
            data=response.data
        )
    
    async def get_investimentos_data(self, version: str = "v1", user_id: Optional[str] = None) -> ScreenData:
        """Monta dados da tela investimentos"""
        params = {"version": version}
        if user_id:
            params["user_id"] = user_id
            
        response = await self.microservice_repository.get_data("/investimentos", params)
        
        if not response.is_success:
            raise Exception(f"Erro ao buscar dados dos investimentos: {response.status_code}")
        
        return ScreenData(
            screen_name="investimentos",
            version=version,
            data=response.data
        )