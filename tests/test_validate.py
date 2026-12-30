import json
from pathlib import Path

import pytest

from invoice_ops_agent.models import Invoice
from invoice_ops_agent.validate import check_duplicate, validate_invoice

EXPECTED = Path(__file__).parent.parent / "samples" / "expected.json"
CASES = json.loads(EXPECTED.read_text(encoding="utf-8"))


def load(position: int, **changes) -> Invoice:
    # expected.json has no "confidence": Gemini adds it, so the test sets one.
    return Invoice(**{**CASES[position]["invoice"], "confidence": 1.0, **changes})


@pytest.mark.parametrize("position", range(4))
def test_sample_invoices(position):
    assert validate_invoice(load(position)) == CASES[position]["expected_errors"]


@pytest.mark.parametrize(
    ("changes", "error"),
    [
        ({"total": "1.00"}, "total_mismatch"),
        ({"tax_id": "B123"}, "invalid_tax_id"),
        ({"tax_id": "B99999999"}, "unknown_supplier"),
    ],
)
def test_each_rule(changes, error):
    assert error in validate_invoice(load(0, **changes))


def test_second_copy_is_a_duplicate():
    seen = set()
    assert check_duplicate(load(0), seen) is None
    assert check_duplicate(load(4), seen) == "duplicate_invoice"

