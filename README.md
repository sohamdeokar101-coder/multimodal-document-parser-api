# 📄 Multimodal Document Parser API

[![CI](https://github.com/sohamdeokar101-coder/multimodal-document-parser-api/actions/workflows/ci.yml/badge.svg)](https://github.com/sohamdeokar101-coder/multimodal-document-parser-api/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


> A standard style for README files

An asynchronous FastAPI service designed to ingest complex multi-format unstructured documents (PDFs, DOCX, scanned images), execute layout analysis, perform Vision-Language (VLM) / OCR extraction, and return structured JSON and LLM-ready Markdown payloads.

[![Standard Readme Compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg?style=flat-square&logo=python)](https://www.python.org/downloads/)
[![PyTest](https://img.shields.io/badge/PyTest-Passed-brightgreen.svg?style=flat-square&logo=pytest)](https://docs.pytest.org/)

## Table of Contents

- [Background](#background)
- [Install](#install)
- [Usage](#usage)
- [Generator](#generator)
- [Badge](#badge)
- [Example READMEs](#example-readmes)
- [Related Efforts](#related-efforts)
- [Maintainers](#maintainers)
- [Contributing](#contributing)
- [Contributors](#contributors)
- [License](#license)

---

## Background

Traditional text extraction tools struggle with multi-column layouts, embedded tables, diagrams, and scanned forms. Standard OCR flattens visual structure, leading to broken chunks and poor retrieval performance in Downstream RAG and LLM applications.

This project implements an enterprise-grade **Multimodal Document Parsing Service**:
- **Multi-Format Processing:** Parses PDFs, Word documents, scanned images, and slides via unified API endpoints.
- **Visual Layout Analysis:** Preserves reading order, headers, lists, embedded images, and complex multi-column structures.
- **Table & Form Extraction:** Extracts complex tabular data and converts structures cleanly into Markdown tables or JSON arrays.
- **VLM & OCR Pipeline:** Uses vision-language models for semantic reconstruction of charts, formulas, and visual elements.
- **Asynchronous Execution:** Built with FastAPI and async background tasks for handling high-throughput document queues.

---

## Install

### Prerequisites
- Python 3.11 or higher
- Tesseract OCR / Poppler utilities (for PDF rendering & OCR fallback)
- Git

### Setup

Clone the repository and set up your virtual environment:

```bash
# Clone the repository
git clone [https://github.com/sohamdeokar101-coder/multimodal-document-parser-api.git](https://github.com/sohamdeokar101-coder/multimodal-document-parser-api.git)
cd multimodal-document-parser-api

# Initialize and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

Usage
1. Launch the FastAPI API Server
Start the local API development server:
Bash
python -m uvicorn src.main:app --reload --port 8000
The interactive API documentation (Swagger UI) will be available at http://127.0.0.1:8000/docs.


2. Parse a Document via API Request (/parse)
Submit a PDF or image file to extract structured markdown and metadata:
Bash
curl -X POST "[http://127.0.0.1:8000/parse](http://127.0.0.1:8000/parse)" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample_documents/financial_report.pdf;type=application/pdf"

Generator
The parser engine converts complex documents into structured JSON payloads containing extracted Markdown, identified block types, bounding box coordinates, and confidence metrics.
Sample API Response Payload (/parse)
JSON
{
  "document_name": "financial_report.pdf",
  "total_pages": 1,
  "status": "completed",
  "extracted_markdown": "# Q3 Financial Summary\n\n| Region | Revenue | Growth |\n| --- | --- | --- |\n| North America | $4.2M | +12% |\n| Europe | $2.8M | +8% |\n\n*Note: Charts reflect audited figures.*",
  "elements": [
    {
      "type": "heading",
      "text": "Q3 Financial Summary",
      "page": 1,
      "confidence": 0.985
    },
    {
      "type": "table",
      "text": "| Region | Revenue | Growth |\n| --- | --- | --- |\n| North America | $4.2M | +12% |\n| Europe | $2.8M | +8% |",
      "page": 1,
      "confidence": 0.962
    }
  ]
}

Badge
Example READMEs
For additional standard README implementations across this repository ecosystem, see:

object-detection-inference-pipeline

tradingview-mcp-server

hybrid-search-rag-system

Related Efforts
FastAPI Framework - High-performance Python web framework.

Unstructured - Open-source document parsing library for LLM workflows.

Standard Readme Specification - Standardized specification for open-source documentation.

---

## 🧪 Development

```bash
cp .env.example .env   # then fill in your local settings (never commit .env)
pip install ruff pytest
ruff check .      # lint
ruff format .     # auto-format
pytest            # run the test suite
```

Every push and pull request runs the same checks in GitHub Actions (`.github/workflows/ci.yml`).

## 📄 License

Released under the [MIT License](LICENSE).
