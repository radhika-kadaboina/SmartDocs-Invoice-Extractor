
import streamlit as st
import pandas as pd

from invoice_extractor import (
    extract_text_from_pdf,
    parse_invoice_text
)

from validation import (
    validate_invoice,
    check_duplicate_invoice
)


st.set_page_config(
    page_title="SmartDocs Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 SmartDocs Invoice Extractor")

st.write(
    "Upload supplier invoices and check their details."
)

uploaded_file = st.file_uploader(
    "Choose an invoice PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("Invoice uploaded successfully!")

    st.write("File name:", uploaded_file.name)

    st.write(
        "File size:",
        f"{uploaded_file.size / 1024:.2f} KB"
    )

    if st.button("Extract and Validate Invoice"):

        with st.spinner("Processing invoice..."):

            extracted_text = extract_text_from_pdf(
                uploaded_file
            )

            if extracted_text.startswith("Error"):
                st.error(extracted_text)

            elif extracted_text.startswith("No readable"):
                st.warning(extracted_text)

            else:

                invoice_data = parse_invoice_text(
                    extracted_text
                )

                st.subheader("Extracted Invoice Details")

                invoice_table = pd.DataFrame(
                    invoice_data.items(),
                    columns=["Field", "Extracted Value"]
                )

                st.dataframe(
                    invoice_table,
                    use_container_width=True,
                    hide_index=True
                )

                st.subheader("Invoice Validation")

                validation_result = validate_invoice(
                    invoice_data
                )

                if validation_result["issues"]:

                    st.error(validation_result["status"])

                    for issue in validation_result["issues"]:
                        st.warning(issue)

                else:

                    st.success(validation_result["status"])

                st.subheader("Duplicate Invoice Check")

                is_duplicate = check_duplicate_invoice(
                    invoice_data
                )

                if is_duplicate:

                    st.error(
                        "Possible Duplicate Invoice Detected!"
                    )

                    st.warning(
                        "This vendor and invoice number "
                        "already exist in our records. "
                        "Human review is required."
                    )

                else:

                    st.success(
                        "No duplicate found in saved records."
                    )

                st.info(
                    "Automated checks do not approve payments. "
                    "Human approval is required."
                )

                with st.expander("View Original PDF Text"):
                    st.text(extracted_text)

else:

    st.info("Please upload an invoice PDF to continue.")
