import pytest
from unittest.mock import patch, MagicMock
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_get_notes_returns_list(client):
    with patch('app.get_db') as mock_db:
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = []
        mock_db.return_value.cursor.return_value = mock_cursor
        response = client.get('/notes')
        assert response.status_code == 200


def test_note_not_found(client):
    with patch('app.get_db') as mock_db:
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = None
        mock_db.return_value.cursor.return_value = mock_cursor
        response = client.get('/notes/99999')
        assert response.status_code == 404  


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200