"""Polyfactory factories for the domain value objects."""

from polyfactory import Use
from polyfactory.factories import DataclassFactory

from project.domain.value_objects import Currency, Price


class PriceFactory(DataclassFactory[Price]):
    """Random Price in any supported currency."""

    amount = Use(DataclassFactory.__faker__.pydecimal, positive=True)


class SmallPriceFactory(PriceFactory):
    """Small Price in any supported currency."""

    amount = Use(DataclassFactory.__faker__.pydecimal, left_digits=2, right_digits=0, positive=True)


class PriceInEurosFactory(PriceFactory):
    """Price always in EUR; amount stays random."""

    currency = Currency.EUR
