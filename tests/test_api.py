from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from PIL import Image

import src.main as api
from src.schemas import ExtractedInvoiceData

client = TestClient(api.app)


def _jpeg_bytes() -> bytes:
    buffer = BytesIO()
    Image.new("RGB", (64, 64), color="white").save(buffer, format="JPEG")
    return buffer.getvalue()


@pytest.fixture
def fake_parser(monkeypatch):
    """Replaces the Groq vision call so tests run offline and without an API key."""

    def _fake(image_bytes: bytes) -> ExtractedInvoiceData:
        assert image_bytes
        return ExtractedInvoiceData(
            invoice_number="INV-9021",
            vendor_name="Acme Cloud Solutions Inc.",
            total_amount=550.0,
            extraction_confidence=0.95,
        )

    monkeypatch.setattr(api, "parse_document_image", _fake)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_parse_document_endpoint(fake_parser):
    response = client.post(
        "/parse-document",
        files={"file": ("invoice.jpg", _jpeg_bytes(), "image/jpeg")},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["data"]["invoice_number"] == "INV-9021"
    assert data["data"]["total_amount"] == 550.0


def test_rejects_non_image_upload():
    response = client.post(
        "/parse-document",
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400


def test_missing_api_key_returns_500(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    response = client.post(
        "/parse-document",
        files={"file": ("invoice.jpg", _jpeg_bytes(), "image/jpeg")},
    )
    assert response.status_code == 500
    assert "GROQ_API_KEY" in response.json()["detail"]
