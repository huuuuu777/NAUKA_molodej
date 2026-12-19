import pytest
from src.models.research_project import ResearchProject
from src.models.user import User
from src.services.project_permission_service import ProjectPermissionService
from types import SimpleNamespace


def test_can_delete_project_with_owner_id_not_match():
    
    user = SimpleNamespace(id=5)
    project_owner = SimpleNamespace(owner_id=10)

    assert ProjectPermissionService.can_delete_project(user, project_owner) is False


def test_can_delete_project_with_owner_id_match():

    user = SimpleNamespace(id=5)
    project_owner = SimpleNamespace(owner_id=5)

    assert ProjectPermissionService.can_delete_project(user, project_owner) is True