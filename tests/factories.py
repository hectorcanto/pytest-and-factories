"""Polyfactory factories for the domain value objects."""

from faker import Faker
from polyfactory import Use
from polyfactory.factories import DataclassFactory
from polyfactory.factories.pydantic_factory import ModelFactory

from project.domain.entities import User
from project.domain.value_objects import Address, Currency, Price
from tests.common import GLOBAL_FAKER, create_faker

_french_faker = Faker(locale="fr_FR")


class PriceFactory(DataclassFactory[Price]):
    """Random Price in any supported currency."""

    amount = Use(DataclassFactory.__faker__.pydecimal, positive=True)


class SmallPriceFactory(PriceFactory):
    """Small Price in any supported currency."""

    amount = Use(DataclassFactory.__faker__.pydecimal, left_digits=2, right_digits=0, positive=True)


class PriceInEurosFactory(PriceFactory):
    """Price always in EUR; amount stays random."""

    currency = Currency.EUR


class AddressFactory(DataclassFactory[Address]):
    """Random Address"""
    __faker__ = GLOBAL_FAKER

    address1 = Use(lambda: AddressFactory.__faker__.street_address())
    address2 = Use(lambda: AddressFactory.__faker__.secondary_address())
    zip = Use(lambda: AddressFactory.__faker__.postcode())
    city = Use(lambda: AddressFactory.__faker__.city())
    state = Use(lambda: AddressFactory.__faker__.state_abbr())
    country_code = Use(lambda: AddressFactory.__faker__.country_code())
    phone_number = Use(lambda: AddressFactory.__faker__.phone_number())


class FrenchAddressFactory(AddressFactory):
    """Address with French locale fields and FR country code

    https://faker.readthedocs.io/en/master/locales/fr_FR.html
    """

    __faker__ = Faker(locale="fr_FR")

    # specific
    state = Use(lambda: FrenchAddressFactory.__faker__.department_name())
    country_code = "FR"

    # generic
    address1 = Use(lambda: FrenchAddressFactory.__faker__.street_address())
    address2 = Use(lambda: FrenchAddressFactory.__faker__.building_number())
    zip = Use(lambda: FrenchAddressFactory.__faker__.postcode())
    city = Use(lambda: FrenchAddressFactory.__faker__.city())
    phone_number = Use(lambda: FrenchAddressFactory.__faker__.phone_number())

class JapanAddressFactory(AddressFactory):

    __faker__ = create_faker(locale="ja_JP")

    state = Use(lambda: JapanAddressFactory.__faker__.jp_state_abbr())
    country_code = "JP"

    address1 = Use(lambda: JapanAddressFactory.__faker__.street_address())
    address2 = Use(lambda: JapanAddressFactory.__faker__.building_number())
    zip = Use(lambda: JapanAddressFactory.__faker__.postcode())
    city = Use(lambda: JapanAddressFactory.__faker__.city())
    phone_number = Use(lambda: JapanAddressFactory.__faker__.phone_number())


class UserFactory(ModelFactory[User]):
    """Random User"""

    first_name = Use(lambda: UserFactory.__faker__.first_name())
    last_name = Use(lambda: UserFactory.__faker__.last_name())
    address = AddressFactory


class FrenchUserFactory(UserFactory):
    """User with a fixed French locale for all faker-generated fields."""

    __faker__ = Faker(locale="fr_FR")

    # you need to define the
    first_name = Use(lambda: FrenchUserFactory.__faker__.first_name())
    last_name = Use(lambda: FrenchUserFactory.__faker__.last_name())
    address = FrenchAddressFactory
