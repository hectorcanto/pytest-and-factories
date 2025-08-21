from datetime import (
    datetime,
    UTC,
)

from polyfactory import Use
from polyfactory.factories import DataclassFactory, TypedDictFactory
from polyfactory.factories.pydantic_factory import ModelFactory

from .sample_models import BasicModel, NestedModel


SEED = 1

class FixedSeedFactory(DataclassFactory):

    # This factory is deterministic
    # use a different seed per project (f.i. the project number
    # Seed can be fixed with a fixture

    __random_seed__ = SEED


class DefaultFactory(ModelFactory[BasicModel]):
    """This factory will be auto-defined"""


class BasicFactory(ModelFactory[BasicModel]):

    integer = Use(ModelFactory.__faker__.pyint, min_value=1, max_value=100, step=2)
    # All abstract classes have access to a faker instance
    random_integer = Use(ModelFactory.__random__.randint, 5, 10)
    # and to the random library


class NestedFactory(ModelFactory[NestedModel]):
    basic = BasicFactory.build
    value = None


class SimpleFactory(TypedDictFactory):

    non_negative_int = Use(TypedDictFactory.__faker__.pyint, min_value=0)
    ranged_int = Use(TypedDictFactory.__random__.randint, 5, 10)
    media_type = Use(TypedDictFactory.__random__.choice, [1, 5])


    @classmethod
    def published_at(cls) -> datetime:
        # This can be make with a regular field, but just to show how to use functions directly
        return cls.__faker__.date_time_between("-1d", "-1h", UTC)
