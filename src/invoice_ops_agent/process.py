import sys
from pathlib import Path

from invoice_ops_agent.extract import extract_invoice
from invoice_ops_agent.validate import check_duplicate, validate_invoice


def main() -> None:
    seen = set()
    for pdf_path in sorted(Path(sys.argv[1]).glob("*.pdf")):
        invoice = extract_invoice(pdf_path)
        errors = validate_invoice(invoice)
        if duplicate := check_duplicate(invoice, seen):
            errors.append(duplicate)
        print(pdf_path.name, ", ".join(errors) or "OK")


if __name__ == "__main__":
    main()
