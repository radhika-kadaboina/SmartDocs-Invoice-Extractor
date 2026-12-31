# SmartDocs – Customer Questions and Assumptions

## 1. Purpose

This document describes the questions I would ask the customer before developing a complete invoice-processing solution and the assumptions made while building the initial version of SmartDocs.

## 2. Questions for the Customer

### Q1. Which invoice formats should the application support?

Should the application accept digitally generated PDFs, scanned PDFs, images, or Excel files?

### Q2. Which currencies and date formats are commonly used?

Should the application support INR only or multiple currencies? Which date formats are used by suppliers?

### Q3. How should duplicate invoices be identified?

Should duplicate detection be based on vendor name and invoice number, or should invoice date and total amount also be considered?

### Q4. What should happen when invoice information is missing or unclear?

Should the application automatically flag the invoice for human review rather than attempting to guess missing information?

### Q5. How should invoice information be stored and protected?

What data retention, access control, and privacy requirements should be followed?

### Q6. Are there different invoice layouts?

Should the application support different formats and layouts from multiple suppliers?

## 3. Assumptions Made for the Initial Version

1. The initial application supports PDF invoices.
2. Sample invoices use INR currency.
3. Duplicate invoices are identified using vendor name and invoice number.
4. Missing vendor information requires human review.
5. Invoice totals are validated using Subtotal + Tax = Total Due.
6. The initial extraction logic is designed around the supplied sample invoice layouts.
7. Image-based scanned invoices require OCR support, which is not implemented in the current version.
8. Invoice information is stored locally using a JSON file for duplicate checking.
9. Automated validation does not mean an invoice is approved for payment.
10. Human approval is mandatory before payment processing.

## 4. Decisions for Future Development

- Support multiple invoice formats.
- Add OCR for scanned documents.
- Improve extraction for different vendor layouts.
- Add more validation rules.
- Introduce confidence scores for extracted fields.
- Improve secure storage and access control.

## 5. Conclusion

These questions and assumptions helped define the scope of the initial SmartDocs application.

The assumptions are temporary and should be confirmed with the customer before developing a production-ready solution.
