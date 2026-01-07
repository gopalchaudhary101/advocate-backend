from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.users import router as users_router
from app.api.v1.endpoints.cases import router as cases_router
from app.api.v1.endpoints.appointments import router as appointments_router
from app.api.v1.endpoints.profile import router as profile_router
from app.api.v1.endpoints.admin import router as admin_router
from app.api.v1.endpoints.analytics import router as analytics_router
from app.api.v1.endpoints.notifications import router as notifications_router
from app.api.v1.endpoints.messages import router as messages_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(cases_router)
api_router.include_router(appointments_router)
api_router.include_router(profile_router)
api_router.include_router(admin_router)
api_router.include_router(analytics_router)
api_router.include_router(notifications_router)
api_router.include_router(messages_router)
from app.api.v1.endpoints.documents import router as documents_router
api_router.include_router(documents_router)
from app.api.v1.endpoints.payments import router as payments_router

api_router.include_router(payments_router)
