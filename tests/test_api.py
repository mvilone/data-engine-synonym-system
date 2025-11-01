from fastapi.testclient import TestClient
from app.main import app  # import the FastAPI app
import pytest

client = TestClient(app)  # create a test client for sending requests

def test_get_synonyms():
    """
    Test the /synonyms endpoint:
    - Checks that the endpoint responds with HTTP 200
    - Ensures the response is a list
    - Verifies that each item has the expected keys
    """
    response = client.get("/synonyms")  # send GET request to endpoint
    assert response.status_code == 200

    data = response.json()
    
    # check that response is a list
    assert isinstance(data, list)
    
    # check that each item has 'id', 'word', and 'synonyms'
    for item in data:
        assert "id" in item
        assert "word" in item
        assert "synonyms" in item
