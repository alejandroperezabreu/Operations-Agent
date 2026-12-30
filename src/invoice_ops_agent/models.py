from datetime import date
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, Field, WithJsonSchema

# Ask Gemini for a plain number, but keep Decimal in Python.
Amount = Annotated[Decimal, WithJsonSchema({"type": "number"})]


class Invoice(BaseModel):
    supplier: str = Field(description="Company that issues the invoice, not the client")
    tax_id: str = Field(description="NIF or CIF of the supplier")
    number: str
    issue_date: date
    net_amount: Amount
    vat_rate: Amount = Field(description="VAT percentage, for example 21")
    vat_amount: Amount
    total: Amount
    confidence: float = Field(ge=0, le=1)
