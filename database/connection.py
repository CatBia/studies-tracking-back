"""
Database connection and configuration.
Currently using in-memory storage, but can be easily replaced with a real database.
"""
from typing import List
from models.study_item import StudyItem

# In-memory storage (replace with database connection in production)
_studies_db: List[StudyItem] = []
_next_id = 1


def get_database():
    """
    Get the database instance.
    In production, this would return a database connection.
    """
    return {
        "studies": _studies_db,
        "next_id": _next_id
    }


def get_next_id() -> int:
    """Get the next available ID"""
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id


def reset_database():
    """Reset the database (useful for testing)"""
    global _studies_db, _next_id
    _studies_db = []
    _next_id = 1

