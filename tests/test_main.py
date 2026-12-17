from fastapi.testclient import TestClient
from app.main import app, VERSION

client = TestClient(app)

def test_root():
    r = client.get("/")
    assert r.status_code == 200
    data = r.json()
    assert data["prenom"] == "Simon"
    assert data["nom"] == "NGUEMA"
    assert data["version"] == VERSION