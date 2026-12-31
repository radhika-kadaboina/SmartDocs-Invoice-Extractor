# SmartDocs – PDF Invoice Extraction and Validation

A Python-based web application that extracts important information from PDF invoices, performs basic validation checks, and identifies invoices that require human review.

## 1. Challenge

**The Invoice That Almost Got Paid**

The objective of this challenge is to build a simple invoice-processing tool that helps city council accounts teams identify missing information, incorrect totals, and possible duplicate invoices before payment processing.

## 2. Problem Statement

Manually reviewing supplier invoices can be time-consuming and may lead to human errors.

SmartDocs aims to simplify the initial invoice review process by extracting important invoice details and performing automated validation checks.

The application helps identify:
- Missing invoice information.
- Incorrect invoice totals.
- Possible duplicate invoices.
- Invoices that require human review.

The application does not approve or process payments automatically. Final approval must always be performed by a human.

## 3. Questions for the Customer

Before developing a real-world invoice-processing system, I would ask the following questions:

1. Which invoice formats should the application support (PDF, scanned images, or Excel)?
2. Which currencies and date formats are commonly used?
3. How should duplicate invoices be identified?
4. What should happen when invoice details are missing or unclear?
5. How should invoice information be stored and protected?
6. Should the system support different invoice layouts from multiple vendors?

## 4. Assumptions

For the initial version, I made the following assumptions:

- The application supports PDF invoices.
- Sample invoices use INR currency.
- Duplicate invoices are identified using vendor name and invoice number.
- Missing vendor information requires human review.
- Invoice totals are checked using Subtotal + Tax = Total Due.
- Unclear or incorrect information should not be automatically approved.
- Human approval is mandatory before payment.

## 5. What I Built

SmartDocs is a web application developed using Python and Streamlit.

It allows users to upload PDF invoices, extract invoice details, and perform basic validation checks through a simple interface.

### Key Features

**1. PDF Upload**
- Upload supplier invoices in PDF format.

**2. Text Extraction**
- Extract text from PDF documents using PyMuPDF.

**3. Invoice Information Extraction**

The application extracts the following information from supported sample invoice layouts:

- Vendor Name
- Invoice Number
- Invoice Date
- Due Date
- Item Description
- Quantity
- Unit Price
- Subtotal
- Tax
- Total Due

**4. Invoice Validation**
- Check whether vendor information is available.
- Check whether invoice number is available.
- Compare Subtotal + Tax with Total Due.
- Identify amount mismatches.

**5. Duplicate Invoice Detection**
- Compare vendor name and invoice number with previously saved records.
- Identify possible duplicate invoices.

**6. Human Review**
- Display warnings when validation issues are identified.
- Show a clear validation status.
- Keep human approval mandatory.

**7. Original PDF Text**
- Display the extracted text for review and troubleshooting.

## 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| Pandas | Tabular data display |
| Regular Expressions | Invoice field extraction |
| JSON | Storing duplicate invoice records |

## 7. Project Structure

```text
SmartDocs-Invoice-Extractor/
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

## 8. How to Run the Application

### Prerequisites

- Python 3.10 or above
- pip package manager

### Step 1: Clone the Repository

```bash
git clone https://github.com/radhika-kadaboina/SmartDocs-Invoice-Extractor.git
```

### Step 2: Open the Project Folder

```bash
cd SmartDocs-Invoice-Extractor
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 9. Verification and Testing

The following test scenarios were performed using sample PDF invoices.

| Test Scenario | Expected Result | Actual Result |
|---|---|---|
| Normal invoice | Validation checks pass | Passed |
| Duplicate invoice | Duplicate detected | Passed |
| Missing vendor | Human review required | Passed |
| Incorrect total | Amount mismatch detected | Passed |
| Poor-quality scanned invoice | Unreadable text or review warning | Not tested |

### Testing Observations

- A normal invoice passed the basic validation checks.
- Uploading the same invoice again identified it as a possible duplicate.
- An invoice without vendor information was flagged for human review.
- An invoice with an incorrect total was flagged because Subtotal + Tax did not match Total Due.
- Poor-quality scanned invoice handling has not yet been tested.

## 10. AI Usage

AI assistance was used during development to:

- Understand the challenge requirements.
- Get guidance on Python implementation.
- Troubleshoot coding errors.
- Improve application functionality.
- Prepare project documentation.

The current application uses Python-based PDF text extraction, regular expressions, and validation logic.

**No external AI API is integrated into the current application.**

## 11. Limitations

- The current extraction logic is designed for the sample invoice layouts and may not work correctly with every vendor format.
- Image-based scanned PDFs are not currently supported through OCR.
- Only basic invoice validation checks are implemented.
- Currency and date-format handling is limited.
- Extraction confidence scores are not currently available.

## 12. Future Improvements

- Add OCR support for scanned invoices.
- Support multiple vendor invoice layouts.
- Improve invoice field extraction.
- Add more validation rules.
- Introduce extraction confidence scores.
- Improve error handling and data protection.
- Explore AI-based invoice extraction.

## 13. Important Note

SmartDocs is an invoice extraction and validation support tool.

It identifies possible issues and helps accounts teams review invoices before payment processing.

**Automated checks do not approve payments. Human approval is always required.**

## 14. GitHub Repository

[View SmartDocs – Invoice Extractor on GitHub](https://github.com/radhika-kadaboina/SmartDocs-Invoice-Extractor)

## 15. Project Status

Initial working version completed with basic PDF extraction, validation, and duplicate detection.

Further improvements, including OCR and support for different invoice layouts, are planned.
