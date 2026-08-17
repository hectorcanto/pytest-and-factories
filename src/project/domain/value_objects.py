from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum, auto


class Currency(StrEnum):
    @staticmethod
    def _generate_next_value_(name, start, count, last_values):
        return name

    EUR = auto()
    USD = auto()
    GBP = auto()
    JPY = auto()
    SEK = auto()


@dataclass(frozen=True, slots=True)
class Price:
    amount: int | float
    currency: Currency

    def __post_init__(self) -> None:
        if self.amount < 0:
            raise ValueError("Price amount cannot be negative")

    def convert_to(self, currency: Currency, rate: Decimal) -> Price:
        if rate <= 0:
            raise ValueError("Exchange rate must be positive")
        return Price(amount=self.amount * rate, currency=currency)

    def __add__(self, other: Price) -> Price:
        if self.currency != other.currency:
            raise ValueError("Cannot sum prices in different currencies")
        return Price(amount=self.amount + other.amount, currency=self.currency)
