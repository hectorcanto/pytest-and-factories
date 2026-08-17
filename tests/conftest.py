"""
Conftest

Conftest is the `__init__.py` of pytest

Conftest files can be present in any test subfolder (subpackage) and they will be evaluated
if a single test inside that subpackage is collected (gathered to be run)

Usually most fixtures are placed in conftest files, and they are referenceable from any file in its
path down without importing.

So, instead of adding fixtures in test files, do it in the most convenient conftest.

Placing fixture in conftest let you make it:
- easier to the reader to look for available fixtures
- reuse fixtures
- less clutter in texts
- evaluate fixtures only if they are used
- prevent issues with function names

Additionally, you can set up a lot of things in conftest:
- register fixtures
- configure things like logging
- prompt things
- add hooks to pytest
- set markers
- add configurations

"""

from faker import Faker
from polyfactory import BaseFactory
from polyfactory.factories import DataclassFactory
from polyfactory.pytest_plugin import register_fixture
import pytest

from tests.extensions.faker_ext import StatesProvider
from tests.factories import PriceFactory, AddressFactory


@pytest.fixture
def test_name(request) -> str:
    """Shortcut fixture to obtain the test name"""
    return request.node.name

# TODO: parametrized fixture, indirect parametrized fixture


register_fixture(PriceFactory, name="price_fx")
fake = Faker()
AddressFactory.__faker__.add_provider(StatesProvider)

def pytest_configure(config):
    """General configuration between running the test suite"""

    # TODO
    # configure_test_logging(info_logs=("asyncio", "blib2to3"))
    # log_basic_conf(FORBIDDEN_WORDS)
    BaseFactory.__faker__.add_provider(StatesProvider)
    DataclassFactory.__faker__.add_provider(StatesProvider)
    AddressFactory.__faker__.add_provider(StatesProvider)





@pytest.fixture(scope="session", autouse=True)
def register_fake_providers():
    fake.add_provider(StatesProvider)
