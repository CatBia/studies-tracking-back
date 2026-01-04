"""
Presentation layer - API routes and request/response handling.
This layer handles HTTP requests and delegates to the service layer.
"""
from fastapi import APIRouter, Depends
from typing import List
from models.study_item import StudyItem, StudyItemCreate, StudyItemUpdate
from services.study_service import StudyService

router = APIRouter(prefix="/api", tags=["studies"])


def get_study_service() -> StudyService:
    """Dependency injection for study service"""
    return StudyService()


@router.get("/studies", response_model=List[StudyItem])
async def get_studies(service: StudyService = Depends(get_study_service)):
    """Get all study items"""
    return service.get_all_studies()


@router.get("/studies/{study_id}", response_model=StudyItem)
async def get_study(study_id: int, service: StudyService = Depends(get_study_service)):
    """Get a specific study item by ID"""
    return service.get_study_by_id(study_id)


@router.post("/studies", response_model=StudyItem, status_code=201)
async def create_study(
    study: StudyItemCreate,
    service: StudyService = Depends(get_study_service)
):
    """Create a new study item"""
    return service.create_study(study)


@router.put("/studies/{study_id}", response_model=StudyItem)
async def update_study(
    study_id: int,
    study_update: StudyItemUpdate,
    service: StudyService = Depends(get_study_service)
):
    """Update a study item"""
    return service.update_study(study_id, study_update)


@router.delete("/studies/{study_id}", status_code=204)
async def delete_study(study_id: int, service: StudyService = Depends(get_study_service)):
    """Delete a study item"""
    service.delete_study(study_id)
    return None

