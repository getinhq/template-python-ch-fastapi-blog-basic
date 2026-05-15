from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_list_posts():
    assert client.get('/posts/').status_code == 200
