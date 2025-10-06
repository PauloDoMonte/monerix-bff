from fastapi import APIRouter, HTTPException, Query, Depends
from typing import Optional
from datetime import datetime

from ....domain.use_cases.screen_use_case import ScreenUseCase
from ....infra.external.microservice_client import HttpMicroserviceRepository
from ...schemas.response_schemas import ScreenResponseSchema, ErrorResponseSchema, HealthCheckResponseSchema


# Dependency injection
def get_screen_use_case() -> ScreenUseCase:
    repository = HttpMicroserviceRepository()
    return ScreenUseCase(repository)


router = APIRouter()


@router.get("/health", response_model=HealthCheckResponseSchema)
async def health_check():
    """Health check endpoint"""
    repository = HttpMicroserviceRepository()
    microservice_healthy = await repository.health_check()
    
    return HealthCheckResponseSchema(
        status="healthy" if microservice_healthy else "unhealthy",
        microservice_healthy=microservice_healthy,
        timestamp=datetime.now()
    )


@router.get("/home", response_model=ScreenResponseSchema)
async def get_home(
    version: str = Query("v1", description="Versão da tela"),
    user_id: Optional[str] = Query(None, description="ID do usuário"),
    use_case: ScreenUseCase = Depends(get_screen_use_case)
):
    """Endpoint para buscar dados da tela home"""
    try:
        screen_data = await use_case.get_home_data(version=version, user_id=user_id)
        return ScreenResponseSchema(
            screen_name=screen_data.screen_name,
            version=screen_data.version,
            data=screen_data.data,
            last_updated=screen_data.last_updated
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/dashboard", response_model=ScreenResponseSchema)
async def get_dashboard(
    version: str = Query("v1", description="Versão da tela"),
    user_id: Optional[str] = Query(None, description="ID do usuário"),
    use_case: ScreenUseCase = Depends(get_screen_use_case)
):
    """Endpoint para buscar dados da tela dashboard"""
    try:
        screen_data = await use_case.get_dashboard_data(version=version, user_id=user_id)
        return ScreenResponseSchema(
            screen_name=screen_data.screen_name,
            version=screen_data.version,
            data=screen_data.data,
            last_updated=screen_data.last_updated
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/receitas", response_model=ScreenResponseSchema)
async def get_receitas(
    version: str = Query("v1", description="Versão da tela"),
    user_id: Optional[str] = Query(None, description="ID do usuário"),
    use_case: ScreenUseCase = Depends(get_screen_use_case)
):
    """Endpoint para buscar dados da tela receitas"""
    try:
        screen_data = await use_case.get_receitas_data(version=version, user_id=user_id)
        return ScreenResponseSchema(
            screen_name=screen_data.screen_name,
            version=screen_data.version,
            data=screen_data.data,
            last_updated=screen_data.last_updated
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/despesas", response_model=ScreenResponseSchema)
async def get_despesas(
    version: str = Query("v1", description="Versão da tela"),
    user_id: Optional[str] = Query(None, description="ID do usuário"),
    use_case: ScreenUseCase = Depends(get_screen_use_case)
):
    """Endpoint para buscar dados da tela despesas"""
    try:
        screen_data = await use_case.get_despesas_data(version=version, user_id=user_id)
        return ScreenResponseSchema(
            screen_name=screen_data.screen_name,
            version=screen_data.version,
            data=screen_data.data,
            last_updated=screen_data.last_updated
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/investimentos", response_model=ScreenResponseSchema)
async def get_investimentos(
    version: str = Query("v1", description="Versão da tela"),
    user_id: Optional[str] = Query(None, description="ID do usuário"),
    use_case: ScreenUseCase = Depends(get_screen_use_case)
):
    """Endpoint para buscar dados da tela investimentos"""
    try:
        screen_data = await use_case.get_investimentos_data(version=version, user_id=user_id)
        return ScreenResponseSchema(
            screen_name=screen_data.screen_name,
            version=screen_data.version,
            data=screen_data.data,
            last_updated=screen_data.last_updated
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))