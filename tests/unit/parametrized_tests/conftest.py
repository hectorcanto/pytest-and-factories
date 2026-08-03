import dataclasses

import httpx
import pytest

from tests.common import ENVIRONMENTS, Environment



@pytest.fixture(params=ENVIRONMENTS, ids=lambda env: env.name)
def environment(request: pytest.FixtureRequest) -> Environment:
    return request.param


@pytest.fixture
async def async_client(environment: Environment) -> httpx.AsyncClient:
    async with httpx.AsyncClient(
            base_url=environment.base_url, timeout=environment.timeout
    ) as client:
        yield client
