import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_get_notes_returns_list(client):
    response = client.get('/notes')
    assert response.status_code == 200


def test_note_not_found(client):
    response = client.get('/notes/99999')
    assert response.status_code == 404