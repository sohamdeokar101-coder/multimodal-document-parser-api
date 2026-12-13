from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool

from src.parser import parse_document_image
from src.schemas import ParsingResponse

app = FastAPI(
    title="Multi-Modal Intelligent Document Parser API",
    description="Extracts structured JSON schemas from document images using Vision LLMs.",
    version="1.0.0",
)


@app.get("/")
def health_check():
    return {"status": "online", "message": "Multi-Modal Document Parser API running"}


@app.post("/parse-document", response_model=ParsingResponse)
async def parse_document_endpoint(file: UploadFile = File(...)):
    """Accepts document image upload (PNG, JPG, JPEG) and returns parsed JSON schema."""
    if not (file.content_type or "").startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Please upload an image file (PNG, JPG, JPEG).",
        )

    try:
        image_bytes = await file.read()
        # The Groq client is synchronous: run it in a worker thread so the event loop
        # keeps serving other requests while the vision model responds.
        extracted_data = await run_in_threadpool(parse_document_image, image_bytes)

        return ParsingResponse(
            filename=file.filename,
            status="success",
            data=extracted_data,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to parse document: {e!s}",
        ) from e
