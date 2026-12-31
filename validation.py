
import json
import os


def validate_invoice(invoice_data):

    issues = []

    vendor = invoice_data.get("Vendor", "Not found")
    invoice_number = invoice_data.get("Invoice Number", "Not found")

    if vendor == "Not found":
        issues.append("Vendor name is missing.")

    if invoice_number == "Not found":
        issues.append("Invoice number is missing.")

    try:
        subtotal = float(
            invoice_data["Subtotal"].replace(",", "")
        )

        tax = float(
            invoice_data["Tax"].replace(",", "")
        )

        total_due = float(
            invoice_data["Total Due"].replace(",", "")
        )

        calculated_total = subtotal + tax

        if abs(calculated_total - total_due) > 0.01:
            issues.append(
                "Total Due does not match Subtotal + Tax."
            )

    except (ValueError, KeyError, AttributeError):
        issues.append("Invoice amounts are missing or invalid.")

    if issues:
        return {
            "status": "Human Review Required",
            "issues": issues
        }

    return {
        "status": "Checks Passed - Awaiting Human Approval",
        "issues": []
    }


def check_duplicate_invoice(invoice_data):

    folder_path = os.path.dirname(__file__)

    records_file = os.path.join(
        folder_path,
        "documents",
        "invoice_records.json"
    )

    vendor = invoice_data.get("Vendor", "").strip().lower()
    invoice_number = invoice_data.get(
        "Invoice Number", ""
    ).strip().lower()

    if not vendor or not invoice_number:
        return False

    if vendor == "not found" or invoice_number == "not found":
        return False

    with open(records_file, "r", encoding="utf-8") as file:
        records = json.load(file)

    for record in records:

        old_vendor = record.get("Vendor", "").strip().lower()
        old_number = record.get(
            "Invoice Number", ""
        ).strip().lower()

        if vendor == old_vendor and invoice_number == old_number:
            return True

    records.append({
        "Vendor": invoice_data["Vendor"],
        "Invoice Number": invoice_data["Invoice Number"]
    })

    with open(records_file, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    return False
