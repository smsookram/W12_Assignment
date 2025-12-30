from fastapi import APIRouter
from api.v1.routes import auth, tasks, health

router = APIRouter(prefix="/api/v1")
router.include_router(health.router, prefix="/health", tags=["Health"])


router.include_router(auth.router)
router.include_router(tasks.router)
router.include_router(health.router)
