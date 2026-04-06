import streamlit as st
import requests

st.set_page_config(page_title="Invoice Extractor", layout="centered")

st.title(" Invoice Extraction System")

uploaded_file = st.file_uploader("Upload Invoice", type=["jpg", "png", "jpeg"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Invoice", use_column_width=True)

    if st.button("Extract Data"):
        with st.spinner("Processing..."):
            response = requests.post(
                "http://127.0.0.1:8000/extract-invoice",
                files={"file": uploaded_file}
            )

            data = response.json()

            st.success("Extraction Completed ")

            st.subheader("📌 Extracted Details")

            st.success(f"Brand: {data.get('brand', '')}")
            st.info(f"Invoice Number: {data.get('invoice_no', '')}")
            st.info(f"Date: {data.get('date', '')}")
            st.info(f"Amount: ₹{data.get('amount', '')}")

        import json

        st.download_button(
            label="Download JSON",
            data=json.dumps(data, indent=4),
            file_name="invoice_data.json",
            mime="application/json"
        )