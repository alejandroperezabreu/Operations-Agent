import re
from decimal import ROUND_HALF_UP, Decimal

from invoice_ops_agent.models import Invoice

TAX_ID_PATTERN = re.compile(r"[A-Z]\d{7}[0-9A-J]|\d{8}[A-Z]|[XYZ]\d{7}[A-Z]")
KNOWN_SUPPLIERS = {"B00000018", "B00000026", "B00000034"}


def check_vat_amount(invoice: Invoice) -> str | None:
    expected = (invoice.net_amount * invoice.vat_rate / 100).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return None if expected == invoice.vat_amount else "vat_amount_mismatch"


def check_total(invoice: Invoice) -> str | None:
    expected = invoice.net_amount + invoice.vat_amount
    return None if expected == invoice.total else "total_mismatch"


def check_tax_id(invoice: Invoice) -> str | None:
    return None if TAX_ID_PATTERN.fullmatch(invoice.tax_id) else "invalid_tax_id"


def check_supplier(invoice: Invoice) -> str | None:
    return None if invoice.tax_id in KNOWN_SUPPLIERS else "unknown_supplier"


def validate_invoice(invoice: Invoice) -> list[str]:
    checks = (check_vat_amount, check_total, check_tax_id, check_supplier)
    return [error for check in checks if (error := check(invoice))]


def check_duplicate(invoice: Invoice, seen: set[tuple[str, str]]) -> str | None:
    key = (invoice.tax_id, invoice.number)
    if key in seen:
        return "duplicate_invoice"
    seen.add(key)
    return None
