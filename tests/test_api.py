import os
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_check():
    """Ensures health check endpoint responds with 200 OK status."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_parse_document_endpoint():
    """Validates end-to-end multi-modal document extraction pipeline."""
    sample_path = "sample_docs/sample_invoice.jpg"
    assert os.path.exists(sample_path), "Sample invoice image missing."

    with open(sample_path, "rb") as image_file:
        response = client.post(
            "/parse-document",
            files={"file": ("sample_invoice.jpg", image_file, "image/jpeg")},
        )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["data"]["invoice_number"] == "INV-9021"
    assert data["data"]["vendor_name"] == "Acme Cloud Solutions Inc."
    assert data["data"]["total_amount"] == 550.0