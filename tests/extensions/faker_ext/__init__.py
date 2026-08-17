"""Faker extensions: custom providers registered on a shared Faker instance."""

from faker import Faker

from .states_provider import StatesProvider

# Shared Faker instance with the custom providers registered.
faker = Faker()
faker.add_provider(StatesProvider)

__all__ = ["faker", "StatesProvider"]
