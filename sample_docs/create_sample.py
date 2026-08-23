from PIL import Image, ImageDraw, ImageFont


def create_sample_invoice():
    """Generates a synthetic invoice image for testing the parser API."""
    img = Image.new("RGB", (600, 700), color="white")
    draw = ImageDraw.Draw(img)

    text = """
    INVOICE #INV-9021
    Vendor: Acme Cloud Solutions Inc.
    Date: 2026-08-20

    --------------------------------------------------
    Item                    Qty    Price    Total
    --------------------------------------------------
    Cloud Server Hosting     2     150.00   300.00
    Database Storage         1     200.00   200.00
    --------------------------------------------------
    Tax (10%):                              50.00
    TOTAL AMOUNT DUE:                     $550.00
    """

    draw.text((30, 40), text, fill="black")
    img.save("sample_docs/sample_invoice.jpg")
    print("✅ Created synthetic sample invoice at 'sample_docs/sample_invoice.jpg'")


if __name__ == "__main__":
    create_sample_invoice()