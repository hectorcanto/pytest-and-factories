from decimal import Decimal

import pytest

from project.domain.value_objects import Price, Currency
from tests.factories import PriceFactory, SmallPriceFactory, PriceInEurosFactory


pytestmark = [pytest.mark.factories]


class TestPriceFactories:

    def test_base_factory(self):
        value = PriceFactory.build()
        assert value.amount >= 0

    def test_small_price_factory(self):
        value = SmallPriceFactory.build()
        assert value.amount <= 100

    def test_euro_price_factory(self):
        value = PriceInEurosFactory.build()
        assert value.currency == 'EUR'

    def test_registered_fixture(self, price_fx):
        value = price_fx.build(amount=100)
        assert value.amount == Decimal('100.0')

    def test_batch_price(self, price_fx):
        values: list[Price] = price_fx.batch(size=10, currency='USD')
        assert len(values) == 10
        assert all(isinstance(value, Price) for value in values)
        assert values[0].currency == Currency.USD