import pytest
from fastapi.testclient import TestClient
from src.main import app
from types import SimpleNamespace
from unittest.mock import Mock
from src.core.dependencies import get_current_user
from src.database.database import get_db


client = TestClient(app)


def test_get():

    response = client.get('/')

    assert response.status_code == 200
    assert response.json() == {
        'message': 'Science Platform API is running'
    }

def test_delete_unauthorized():

    response = client.delete('/projects/1')

    assert response.status_code == 401
    assert response.json() == {
        'detail': 'Not authenticated'
    }

def test_delete_authorized(monkeypatch):

    user_role = SimpleNamespace(name='student')
    test_user = SimpleNamespace(id=5, role=user_role)

    def fixed_user():
        return test_user

    monkeypatch.setitem(app.dependency_overrides, get_current_user, fixed_user)

    result_mock = Mock()
    db_mock = Mock()
    result_mock.scalar_one_or_none.return_value = None
    db_mock.execute.return_value = result_mock

    def fixed_db():
        return db_mock

    monkeypatch.setitem(app.dependency_overrides, get_db, fixed_db)

    response = client.delete('/projects/1')

    assert response.status_code == 404
    assert response.json() == {
        'detail': 'Проект не найден'
    }

def test_delete_authorized_complete(monkeypatch):

    user_role = SimpleNamespace(name='student')
    test_user = SimpleNamespace(id=5, role=user_role)

    def fixed_user():
        return test_user

    monkeypatch.setitem(app.dependency_overrides, get_current_user, fixed_user)

    project_mock = SimpleNamespace(owner_id=5)
    result_mock = Mock()
    db_mock = Mock()
    result_mock.scalar_one_or_none.return_value = project_mock
    db_mock.execute.return_value = result_mock

    def fixed_db():
        return db_mock

    monkeypatch.setitem(app.dependency_overrides, get_db, fixed_db)

    response = client.delete('/projects/1')

    assert response.status_code == 200
    assert response.json() == {
        'message': 'Проект удален'
    }
    
