"""
Persistence layer - handles data access operations.
This layer abstracts the database operations.
"""
from typing import List, Optional
from datetime import datetime
from models.study_item import StudyItem
from database.connection import get_database, get_next_id


class StudyRepository:
    """Repository for study item data access operations"""

    def __init__(self):
        self._db = get_database()
        self._studies = self._db["studies"]

    def get_all(self) -> List[StudyItem]:
        """Get all study items"""
        return self._studies.copy()

    def get_by_id(self, study_id: int) -> Optional[StudyItem]:
        """Get a study item by ID"""
        return next((s for s in self._studies if s.id == study_id), None)

    def create(self, study: StudyItem) -> StudyItem:
        """Create a new study item"""
        now = datetime.now()
        study.id = get_next_id()
        study.created_at = now
        study.updated_at = now
        self._studies.append(study)
        return study

    def update(self, study_id: int, study_update: StudyItem) -> Optional[StudyItem]:
        """Update a study item"""
        study = self.get_by_id(study_id)
        if not study:
            return None

        if study_update.title is not None:
            study.title = study_update.title
        if study_update.description is not None:
            study.description = study_update.description
        if study_update.status is not None:
            study.status = study_update.status

        study.updated_at = datetime.now()
        return study

    def delete(self, study_id: int) -> bool:
        """Delete a study item"""
        study = self.get_by_id(study_id)
        if not study:
            return False

        # Remove the study from the list
        self._studies[:] = [s for s in self._studies if s.id != study_id]
        return True

    def exists(self, study_id: int) -> bool:
        """Check if a study item exists"""
        return self.get_by_id(study_id) is not None

