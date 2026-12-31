# SmartDocs – Invoice Extractor

## 1. Challenge

The Invoice That Almost Got Paid

## 2. Problem Statement

The purpose of this project is to help city council accounts teams extract important information from supplier invoices and identify possible errors before payment processing.

Manually checking invoices can take time. This application extracts invoice details and performs basic validation checks to identify invoices that need human review.

## 3. Questions and Assumptions

### Questions for the Customer

1. Which invoice formats should the application support?
2. Which currencies and date formats are commonly used?
3. How should duplicate invoices be identified?
4. What should happen when invoice information is missing or unclear?
5. How should invoice information be stored and protected?

### Assumptions

- The initial application supports PDF invoices.
- INR is used in the sample invoices.
- Duplicate invoices are identified using vendor name and invoice number.
- Missing or incorrect information requires human review.
- Automated checks do not approve payments.
- Human approval is mandatory before payment.

## 4. What I Built

SmartDocs Invoice Extractor is a Python-based web application built using Streamlit.

### Features

- Upload PDF invoices.
- Extract invoice text using PyMuPDF.
- Extract basic invoice information:
  - Vendor name
  - Invoice number
  - Invoice date
  - Due date
  - Item details
  - Quantity
  - Unit price
  - Subtotal
  - Tax
  - Total due
- Validate invoice amounts.
- Detect possible duplicate invoices.
- Identify missing vendor information.
- Display human review warnings.
- Display the original extracted PDF text.

## 5. Technologies Used

- Python
- Streamlit
- PyMuPDF
- Pandas
- Regular Expressions
- JSON

## 6. Project Structure

```text
SmartDocs_Invoice_Extractor/
│
├── app.py
├── invoice_extractor.py
├── validation.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── documents/
│   └── invoice_records.json
│
└── sample_invoices/
    ├── sample_invoice_1_normal.pdf
    ├── sample_invoice_2_missing_vendor.pdf
    └── sample_invoice_3_wrong_total.pdf
```

## 7. How to Run the Application

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd SmartDocs_Invoice_Extractor
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## 8. Verification Log

| Test | Expected Result | Actual Result |
|---|---|---|
| Normal invoice | Validation successful | Passed |
| Duplicate invoice | Duplicate detected | Passed |
| Missing vendor | Human review required | Passed |
| Incorrect total | Amount mismatch detected | Passed |
| Poor-quality scanned invoice | Review or unreadable text warning | Not tested |

## 9. AI Usage

AI assistance was used to understand the requirements, troubleshoot errors, improve code, and prepare project documentation.

The current application uses Python-based text extraction and validation. No external AI API is integrated.

## 10. Limitations and Future Improvements

- Current extraction logic supports the sample invoice formats and needs improvement for different vendor layouts.
- Image-based scanned invoices need OCR support.
- More invoice formats and currencies can be supported.
- Confidence scores can be added for extracted fields.
- Better error handling and data protection can be implemented.
- AI-based invoice extraction can be considered in future versions.

## 11. Important Note

This application only extracts invoice information and performs basic validation checks.

It does not approve payments automatically. Human approval is required before any payment is processed.

## 12. Demo

Demo link: [Add your demo link here]

## 13. GitHub Repository

Repository link: [Add your GitHub repository link here]
