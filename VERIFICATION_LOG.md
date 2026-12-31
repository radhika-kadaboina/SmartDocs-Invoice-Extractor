# SmartDocs – Verification Log

## 1. Purpose

This document records the test scenarios performed on the SmartDocs PDF Invoice Extraction and Validation application.

The objective is to verify whether the application can extract invoice information, identify missing details, validate invoice totals, and detect possible duplicate invoices.

## 2. Test Environment

- Application: SmartDocs – Invoice Extractor
- Language: Python
- Framework: Streamlit
- PDF Library: PyMuPDF
- Storage: JSON
- Test Data: Fictional sample PDF invoices

## 3. Test Scenarios and Results

### Test Case 1: Normal Invoice

**Input:** `sample_invoice_1_normal.pdf`

**Test:** Uploaded a normal invoice containing vendor name, invoice number, dates, item details, and valid amounts.

**Expected Result:** Invoice information should be extracted and validation checks should pass.

**Actual Result:**
- Invoice details extracted.
- Vendor name identified.
- Invoice number identified.
- Subtotal and tax matched the total due.
- Status: Checks Passed – Awaiting Human Approval.

**Result:** Passed

### Test Case 2: Duplicate Invoice

**Input:** `sample_invoice_1_normal.pdf` uploaded again.

**Test:** Uploaded the same invoice a second time.

**Expected Result:** The application should identify the invoice as a possible duplicate.

**Actual Result:**
- Vendor name matched an existing record.
- Invoice number matched an existing record.
- Duplicate warning displayed.

**Result:** Passed

### Test Case 3: Missing Vendor Information

**Input:** `sample_invoice_2_missing_vendor.pdf`

**Test:** Uploaded an invoice without vendor information.

**Expected Result:** The application should identify the missing vendor name and require human review.

**Actual Result:**
- Vendor name was not found.
- Warning displayed: Vendor name is missing.
- Status: Human Review Required.

**Result:** Passed

### Test Case 4: Incorrect Invoice Total

**Input:** `sample_invoice_3_wrong_total.pdf`

**Test:** Uploaded an invoice where the subtotal and tax did not match the total due.

**Test Values:**
- Subtotal: INR 4,000
- Tax: INR 500
- Calculated Total: INR 4,500
- Invoice Total Due: INR 5,000

**Expected Result:** The application should identify the amount mismatch.

**Actual Result:**
- Amount calculation performed.
- Total mismatch identified.
- Warning displayed: Total Due does not match Subtotal + Tax.
- Status: Human Review Required.

**Result:** Passed

### Test Case 5: Poor-Quality Scanned Invoice

**Input:** Not available.

**Test:** Not performed.

**Expected Result:** The application should identify unreadable invoice content or require human review.

**Actual Result:** Not tested.

**Result:** Not Tested

## 4. Overall Summary

| Metric | Result |
|---|---|
| Test scenarios documented | 5 |
| Passed | 4 |
| Not tested | 1 |
| Failed | 0 |

## 5. Observations

- The application successfully handled the four tested scenarios.
- Duplicate detection uses vendor name and invoice number.
- Basic amount validation identifies incorrect invoice totals.
- Missing vendor information triggers a human review warning.
- OCR support is required to process image-based scanned invoices.

## 6. Conclusion

The initial version of SmartDocs successfully demonstrates basic PDF invoice extraction, validation, and duplicate detection using sample invoice data.

Further testing and improvements are required before using the application in a real-world payment workflow.

**Human approval remains mandatory for all invoices.**
