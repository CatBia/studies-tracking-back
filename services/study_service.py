"""
Business logic layer - handles business rules and validation.
This layer contains the core business logic and orchestrates repository operations.
"""
from typing import List, Optional
from models.study_item import StudyItem, StudyItemCreate, StudyItemUpdate
from persistence.study_repository import StudyRepository
from fastapi import HTTPException


class StudyService:
    """Service for study item business logic"""

    def __init__(self, repository: StudyRepository = None):
        self.repository = repository or StudyRepository()

    def get_all_studies(self) -> List[StudyItem]:
        """Get all study items"""
        return self.repository.get_all()

    def get_study_by_id(self, study_id: int) -> StudyItem:
        """Get a study item by ID"""
        study = self.repository.get_by_id(study_id)
        if not study:
            raise HTTPException(status_code=404, detail="Study not found")
        return study

    def create_study(self, study_data: StudyItemCreate) -> StudyItem:
        """Create a new study item with business validation"""
        # Business validation
        if not study_data.title or not study_data.title.strip():
            raise HTTPException(status_code=400, detail="Title is required")

        if study_data.status not in ["pending", "in_progress", "completed"]:
            raise HTTPException(
                status_code=400,
                detail="Status must be one of: pending, in_progress, completed"
            )

        # Create study item
        study = StudyItem(
            title=study_data.title.strip(),
            description=study_data.description.strip() if study_data.description else None,
            status=study_data.status
        )

        return self.repository.create(study)

    def update_study(self, study_id: int, study_update: StudyItemUpdate) -> StudyItem:
        """Update a study item with business validation"""
        # Check if study exists
        existing_study = self.repository.get_by_id(study_id)
        if not existing_study:
            raise HTTPException(status_code=404, detail="Study not found")

        # Business validation
        if study_update.status and study_update.status not in ["pending", "in_progress", "completed"]:
            raise HTTPException(
                status_code=400,
                detail="Status must be one of: pending, in_progress, completed"
            )

        if study_update.title is not None and not study_update.title.strip():
            raise HTTPException(status_code=400, detail="Title cannot be empty")

        # Create update object
        update_data = StudyItem(
            title=study_update.title.strip() if study_update.title else existing_study.title,
            description=study_update.description.strip() if study_update.description is not None else existing_study.description,
            status=study_update.status if study_update.status else existing_study.status
        )

        updated_study = self.repository.update(study_id, update_data)
        if not updated_study:
            raise HTTPException(status_code=404, detail="Study not found")

        return updated_study

    def delete_study(self, study_id: int) -> None:
        """Delete a study item"""
        if not self.repository.delete(study_id):
            raise HTTPException(status_code=404, detail="Study not found")

