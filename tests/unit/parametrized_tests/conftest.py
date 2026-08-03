import dataclasses

import httpx
import pytest


@dataclasses.dataclass
class Environment:
    name: str
    base_url: str
    timeout: float


ENVIRONMENTS = [
    Environment(name="prod", base_url="https://api.example.local", timeout=5.0),
    Environment(name="staging", base_url="https://staging.example.local", timeout=15.0),
]


@pytest.fixture(params=ENVIRONMENTS, ids=lambda env: env.name)
def environment(request: pytest.FixtureRequest) -> Environment:
    return request.param


@pytest.fixture
async def async_client(environment: Environment) -> httpx.AsyncClient:
    async with httpx.AsyncClient(
            base_url=environment.base_url, timeout=environment.timeout
    ) as client:
        yield client
