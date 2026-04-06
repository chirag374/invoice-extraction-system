import os
import re
import shutil
import tempfile

import pytesseract
from fastapi import FastAPI, File, UploadFile
from PIL import Image

app = FastAPI()

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


@app.post("/extract-invoice")
async def upload(file: UploadFile = File(...)):
    suffix = os.path.splitext(file.filename or "")[1] or ".bin"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        # OCR
        image = Image.open(tmp_path)
        image = image.convert("RGB")
        text = pytesseract.image_to_string(image)

        # Extract data
        invoice_no = re.findall(r"Invoice Number[:\s]*([A-Z0-9-]+)", text)
        date = re.findall(r"Date[:\s]*([0-9./-]+)", text)

       
        amount = []

        match = re.search(r"Invoice\s*Value.*?([0-9]+\.[0-9]+)", text, re.DOTALL)

        if match:
            amount = [match.group(1)]
        else:
            amounts = re.findall(r"\b[0-9]+\.[0-9]+\b", text)
            amount = [a for a in amounts if 100 < float(a) < 5000]

       
        brand = "Unknown"
        if "amazon" in text.lower():
            brand = "Amazon"
        elif "flipkart" in text.lower():
            brand = "Flipkart"
        elif "zomato" in text.lower():
            brand = "Zomato"
        elif "swiggy" in text.lower():
            brand = "Swiggy"
        elif "meesho" in text.lower():
            brand = "Meesho"

     #  BRAND-WISE EXTRACTION

        if brand == "Amazon":
            invoice_no = re.findall(r"Invoice Number[:\s]*([A-Z0-9-]+)", text)
            date = re.findall(r"Date[:\s]*([0-9./-]+)", text)

        elif brand == "Flipkart":
            # invoice_no = re.findall(r"Invoice No[:\s]*([A-Z0-9-]+)", text)
            invoice_no = re.findall(r"Invoice Number\s*#?\s*([A-Z0-9\s]+)", text)
            date = re.findall(r"Order Date[:\s]*([0-9./-]+)", text)

        elif brand == "Zomato":
            invoice_no = re.findall(r"Order ID[:\s]*([A-Z0-9-]+)", text)
            date = re.findall(r"Date[:\s]*([0-9./-]+)", text)

        elif brand == "swiggy":
            invoice_no = re.findall(r"Order ID[:\s]*([A-Z0-9-]+)", text)
            date = re.findall(r"Date[:\s]*([0-9./-]+)", text)

        elif brand == "meesho":
            invoice_no = re.findall(r"Order ID[:\s]*([A-Z0-9-]+)", text)
            date = re.findall(r"Date[:\s]*([0-9./-]+)", text)

        else:
            invoice_no = []
            date = []

        invoice_no = invoice_no[0] if invoice_no else ""
        invoice_no = invoice_no.replace(" ", "")
        date = date[-1] if date else ""
        amount = amount[0] if amount else ""



        return {
            "filename": file.filename,
            "brand": brand,
            "invoice_no": invoice_no,
            "date": date,
            "amount": amount,
            "raw_text": text[:500],
        }

    except Exception as e:
        return {"error": str(e)}

    finally:
        os.unlink(tmp_path)