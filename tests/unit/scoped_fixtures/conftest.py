"""
# Scoped fixtures

Scoped fixtures are only instantiated once per scope, this provides reusability and avoids
repetition. This is specially important for costly fixtures, like writing data to a database.

[Reference in Pytest documentation](https://docs.pytest.org/en/stable/how-to/fixtures.html#scope-sharing-fixtures-across-classes-modules-packages-or-session)

Possible scopes:
- function (default)
- class
- package
- session

A good way to use fixtures is [pytest-mock](https://pytest-mock.readthedocs.io/en/latest/index.html)
"""
import asyncio

import httpx2
import pytest
import pytest_asyncio
from pytest_mock import MockerFixture
from typing import Iterator

from project.sut import SystemUnderTest


@pytest.fixture(scope="session")
def session_fixture():
    yield "session_fixture"


# this fixture is auto-marked with `scope="session"` thanks to session_mocker
# mocker unloads fixtures automatically
@pytest_asyncio.fixture
def session_fixture_with_mocker(session_mocker: MockerFixture) -> Iterator[SystemUnderTest]:
    mock_class = session_mocker.MagicMock(spec=SystemUnderTest)
# mock any method here
    yield mock_class

# NOTE the Iterator[str] return type, this is a way to properly type yielded fixtures
@pytest.fixture(scope="class")
def class_fixture() -> Iterator[str]:
    yield "hello"

"""Loop scope is different and should not be confused with regular fixture cope
However, it is also important as we may also limit the instantiation of async fixtures

Default loop scope depends on configuration
"""
@pytest_asyncio.fixture(loop_scope="function")
async def test_remember_loop():
    await asyncio.sleep(0)


"""This example has a session fixture scope (instantiated once) but attached to the function loop"""
@pytest_asyncio.fixture(scope="session", loop_scope="function")
async def async_client() -> httpx2.AsyncClient:
    async with httpx2.AsyncClient(base_url="https://api.example.com") as client:
        yield client