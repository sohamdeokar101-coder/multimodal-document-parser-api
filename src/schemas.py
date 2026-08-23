from typing import List, Optional
from pydantic import BaseModel, Field


class InvoiceLineItem(BaseModel):
    description: str = Field(description="Description of the product or service")
    quantity: float = Field(default=1.0, description="Quantity billed")
    unit_price: float = Field(description="Unit price of the item")
    total_price: float = Field(description="Total price for this line item")


class ExtractedInvoiceData(BaseModel):
    invoice_number: Optional[str] = Field(default=None, description="Unique invoice ID or identifier")
    vendor_name: Optional[str] = Field(default=None, description="Name of the issuing merchant or organization")
    invoice_date: Optional[str] = Field(default=None, description="Date of the invoice (YYYY-MM-DD if possible)")
    total_amount: float = Field(description="Total invoice balance or final amount due")
    tax_amount: Optional[float] = Field(default=0.0, description="Sales tax or VAT amount")
    line_items: List[InvoiceLineItem] = Field(default_factory=list, description="List of individual items purchased")
    extraction_confidence: float = Field(
        description="Estimated confidence score (0.0 to 1.0) of extracted details"
    )


class ParsingResponse(BaseModel):
    filename: str
    status: str
    data: ExtractedInvoiceData