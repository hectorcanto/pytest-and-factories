import dataclasses
from faker import Faker

from tests.extensions.faker_ext import StatesProvider


@dataclasses.dataclass
class Environment:
    name: str
    base_url: str
    timeout: float


ENVIRONMENTS = [
    Environment(name="prod", base_url="https://api.example.local", timeout=5.0),
    Environment(name="staging", base_url="https://staging.example.local", timeout=15.0),
]

def create_faker(locale: str | None = None) -> Faker:

    faker_instance = Faker(locale=locale)
    faker_instance.add_provider(StatesProvider)
    return faker_instance


GLOBAL_FAKER = create_faker()
