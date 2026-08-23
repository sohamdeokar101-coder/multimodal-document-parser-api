import base64
import json
import os
from io import BytesIO
from PIL import Image
from groq import Groq
from dotenv import load_dotenv
from src.schemas import ExtractedInvoiceData

load_dotenv()


def encode_image_to_base64(image_bytes: bytes) -> str:
    """Converts image byte stream into base64 string format."""
    image = Image.open(BytesIO(image_bytes))
    if image.mode != "RGB":
        image = image.convert("RGB")
    buffered = BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode("utf-8")


def parse_document_image(image_bytes: bytes) -> ExtractedInvoiceData:
    """Invokes Groq Vision LLM to extract structured invoice data matching Pydantic schema."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_api_key_here":
        raise ValueError("GROQ_API_KEY environment variable is not set correctly in .env.")

    client = Groq(api_key=api_key)
    base64_image = encode_image_to_base64(image_bytes)

    prompt = f"""
    Analyze this document image carefully and extract structured invoice details.
    
    You MUST respond with a single valid JSON object matching this schema:
    {json.dumps(ExtractedInvoiceData.model_json_schema(), indent=2)}

    Ensure the returned object strictly follows all key names and data types.
    """

    response = client.chat.completions.create(
        model="qwen/qwen3.6-27b",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        },
                    },
                ],
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.1,
    )

    raw_json_str = response.choices[0].message.content.strip()
    parsed_json = json.loads(raw_json_str)
    return ExtractedInvoiceData(**parsed_json)