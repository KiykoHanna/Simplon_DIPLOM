
from fastapi import FastAPI, HTTPException, Request, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from starlette.middleware.trustedhost import TrustedHostMiddleware
from fastapi import FastAPI, HTTPException, status
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from api.limiter import limiter


from api.routers import (
    annotations,
    datasets,
    detections,
    experiments,
    sequences,
    tracking_results,
    trackers,
    evaluations,
    benchmarks,
    auth
)

from database.connection import engine
from database.config import settings

app = FastAPI(
    title="Tracking Experiments API",
    description=(
        "REST API for accessing tracking datasets, "
        "annotations, detections and experiment results."
    ),
    version="0.1.0",
)

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
)

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    return response

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.allowed_hosts,
)

# Routes ---
app.include_router(annotations.router)
app.include_router(datasets.router)
app.include_router(sequences.router)
app.include_router(detections.router)
app.include_router(tracking_results.router)
app.include_router(experiments.router)
app.include_router(trackers.router)
app.include_router(evaluations.router)
app.include_router(benchmarks.router)
app.include_router(auth.router)


# Endpoints ---
@app.get("/health", tags=["Health"])
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "status": "error",
                "database": "unavailable",
            },
        )