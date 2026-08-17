"""Samples of scoped fixtures

Note that we don't need to import fixtures available in conftest given that
they are listed in a conftest of the upstream path

In IDEs you can navigate directly to the fixture

"""

import pytest


# use fixture parameter 'name' to prevent naming issues
# IDE navigation is still possible
@pytest.fixture(scope="function", name="local_fixture")
def local_fixture_fx():
    yield "local_fixture"


# you can mark tests globally for a whole package, implicit but convenient sometimes
pytestmark = [
    pytest.mark.usefixtures("local_fixture"),
    pytest.mark.scoped_fixtures,  # try pytest -m scoped_fixturesF
]


class TestOne:

    def test_one_a(self, class_fixture: str, local_fixture):
        assert class_fixture == "hello"
        assert local_fixture == "local_fixture"

    def test_one_b(self, class_fixture):
        assert type(class_fixture) is str

    # use this to load things without using them, prevents IDE complaints
    @pytest.mark.usefixtures("local_fixture")
    def test_one_c(self, session_fixture):
        assert session_fixture == "session_fixture"


class TestTwo:

    # Class fixture is instantiated twice, one per class
    def test_two_a(self, class_fixture):
        assert class_fixture == "hello"

    # Session fixture is instantiated only once in the whole run (suite)
    def test_two_b(self, session_fixture):
        assert session_fixture == "session_fixture"
