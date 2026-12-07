
from fastapi import FastAPI


from src.config import settings
from src.routers.health import router as health_router
from src.routers.models import router as models_router
from src.routers.experiments import router as experiments_router
from src.routers.annotations import router as annotations_router


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
)

app.include_router(health_router)
app.include_router(models_router)
app.include_router(experiments_router)
app.include_router(annotations_router)