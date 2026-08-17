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
- configure things like log
- prompt things
- add hooks to pytest
- set markers
- add configurations

"""

import pytest

from project.domain.value_objects import Price
from tests.factories import PriceFactory
from polyfactory.pytest_plugin import register_fixture


@pytest.fixture
def test_name(request) -> str:
    """Shortcut fixture to obtain the test name"""
    return request.node.name

# TODO: parametrized fixture, indirect parametrized fixture


register_fixture(PriceFactory, name="price_fx")