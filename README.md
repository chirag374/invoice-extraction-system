# 🧾✨ Invoice Extraction System ✨🧾

##  Overview
This project is a multi-brand invoice extraction system that uses OCR (Tesseract) and FastAPI to extract important details from invoices. It supports multiple platforms such as Amazon, Flipkart, Myntra, Zomato, and Swiggy.

---

##  Features
- Automatic brand detection
- Extracts:
  - Invoice Number
  - Invoice Date
  - Total Amount
- Supports multiple brands
- FastAPI backend for processing
- Streamlit UI for easy usage
- Download extracted data as JSON

---

##  Tech Stack
- Python
- FastAPI
- Streamlit
- Pytesseract (OCR)
- Pillow
- Regex

---

##  Project Structure
Invoice_Extraction/
│
├── Input/
├── Code/
├── Output/

---

## ▶ How to Run

### Install dependencies
pip install -r requirements.txt

### Run backend
python -m uvicorn app:app --reload

### Run UI
python -m streamlit run app_ui.py

---

##  Supported Brands
- Amazon
- Flipkart
- Myntra
- Zomato
- Swiggy

---

##  Sample Output
{
  "brand": "Amazon",
  "invoice_no": "AMD2-2422785",
  "date": "18.02.2026",
  "amount": "899.00"
}

---

##  Author
Chirag Bhargava