import httpx
import pytest

from tests.unit.parametrized_tests.conftest import Environment


# TODO intercept call and return 200 magically
# this will run 2 tests name test_health_check[prod] and test_health_check[staging]
@pytest.mark.asyncio
async def test_health_check(async_client: httpx.AsyncClient) -> None:
    response = await async_client.get("/health")
    assert response.status_code == 200


# fixtures can be parametrized in the test itself, which might be convenient sometimes
# especially on data fixtures
@pytest.mark.parametrize("environment", ["prod"], indirect=True)
async def test_prod_only(environment: Environment, async_client: httpx.AsyncClient) -> None:
    assert environment.name == "prod"


