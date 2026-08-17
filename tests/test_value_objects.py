"""
Tests for the Price value object and its Currency enum.

Focuses on the main error paths: negative amounts, invalid exchange rates,
and cross-currency arithmetic.
"""

from decimal import Decimal

import pytest

from project.domain.value_objects import Currency, Price


class Test_Currency:
    def test_values_are_uppercase_iso_codes(self):
        assert Currency.EUR.value == "EUR"
        assert Currency.USD.value == "USD"
        assert Currency.GBP.value == "GBP"
        assert Currency.SEK.value == "SEK"

    @pytest.mark.parametrize("code", ["EUR", "USD", "GBP", "SEK"])
    def test_can_be_built_from_its_value(self, code):
        assert Currency(code) is Currency[code]


class Test_PriceNegativeAmount:
    def test_raises_on_negative_amount(self):
        with pytest.raises(ValueError, match="cannot be negative"):
            Price(Decimal("-0.01"), Currency.EUR)

    def test_accepts_zero(self):
        Price(Decimal("0"), Currency.EUR)


class Test_PriceConvertTo:
    def test_raises_on_non_positive_rate(self):
        price = Price(Decimal("10"), Currency.EUR)
        with pytest.raises(ValueError, match="Exchange rate must be positive"):
            price.convert_to(Currency.USD, Decimal("0"))

    def test_raises_on_negative_rate(self):
        price = Price(Decimal("10"), Currency.EUR)
        with pytest.raises(ValueError, match="Exchange rate must be positive"):
            price.convert_to(Currency.USD, Decimal("-1.5"))

    def test_returns_new_price_in_target_currency(self):
        price = Price(Decimal("10"), Currency.EUR)
        converted = price.convert_to(Currency.USD, Decimal("1.1"))
        assert converted.amount == Decimal("11.0")
        assert converted.currency is Currency.USD

    def test_does_not_mutate_original_price(self):
        price = Price(Decimal("10"), Currency.EUR)
        price.convert_to(Currency.USD, Decimal("1.1"))
        assert price.amount == Decimal("10")
        assert price.currency is Currency.EUR


class Test_PriceAdd:
    def test_raises_when_currencies_differ(self):
        euros = Price(Decimal("10"), Currency.EUR)
        dollars = Price(Decimal("10"), Currency.USD)
        with pytest.raises(ValueError, match="different currencies"):
            euros + dollars

    def test_sums_when_currencies_match(self):
        result = Price(Decimal("10"), Currency.EUR) + Price(Decimal("2.50"), Currency.EUR)
        assert result.amount == Decimal("12.50")
        assert result.currency is Currency.EUR
