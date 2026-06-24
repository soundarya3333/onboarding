import os
import pytest
import json
from unittest.mock import patch
from generate_report import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_route(client):
    """Test the home page loads correctly."""
    rv = client.get('/')
    assert rv.status_code == 200
    assert b"Employee Onboarding Portal" in rv.data

def test_onboard_missing_data(client):
    """Test onboarding fails with missing fields."""
    # Test completely empty JSON
    rv = client.post('/onboard', json={})
    assert rv.status_code == 400
    data = json.loads(rv.data)
    assert "No data provided" in data['error']

    # Test JSON with some but not all required fields
    rv = client.post('/onboard', json={"name": "Test"})
    assert rv.status_code == 400
    data = json.loads(rv.data)
    assert "Missing fields" in data['error']

def test_onboard_success(client):
    """Test successful onboarding request."""
    # Ensure reports directory exists
    os.makedirs("reports", exist_ok=True)

    payload = {
        "name": "Test User",
        "role": "Software Engineer",
        "department": "Engineering",
        "email": "test@example.com",
        "manager": "Manager Name",
        "start_date": "2023-01-01",
        "location": "Remote"
    }

    # Mocking the send_email function to avoid side effects
    with patch('generate_report.send_email') as mock_send:
        rv = client.post('/onboard', json=payload)
        assert rv.status_code == 200
        data = json.loads(rv.data)
        assert data['success'] is True
        assert "Onboarding email sent" in data['message']

        # Check if PDF file exists
        pdf_filename = data['report']
        pdf_path = os.path.join("reports", pdf_filename)
        assert os.path.exists(pdf_path)

def test_get_report_not_found(client):
    """Test error when report doesn't exist."""
    rv = client.get('/report/non_existent.pdf')
    assert rv.status_code == 404
