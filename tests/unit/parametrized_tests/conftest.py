import dataclasses

import httpx2
import pytest

from tests.common import ENVIRONMENTS, Environment



@pytest.fixture(params=ENVIRONMENTS, ids=lambda env: env.name)
def environment(request: pytest.FixtureRequest) -> Environment:
    return request.param


@pytest.fixture
async def async_client(environment: Environment) -> httpx2.AsyncClient:
    async with httpx2.AsyncClient(
            base_url=environment.base_url, timeout=environment.timeout
    ) as client:
        yield client
