from polyfactory import Use
from polyfactory.factories import DataclassFactory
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



class SimpleFactory:

    non_negative_int = Use(SQLAlchemyFactory.__faker__.pyint, min_value=0)
    ranged_int = Use(SQLAlchemyFactory.__random__.randint, 5, 10)
    platform_media_type = Use(ModelFactory__random__.choice, [PlatformMediaType.INSTAGRAM, PlatformMediaType.TIKTOK])


    @classmethod
    def published_date(cls) -> datetime:  # This can be make with a regular field, but just to show how to use functions directly
        return cls.__faker__.date_time_between("-1d", "-1h", timezone.utc)

class AdvancedFactory:
    # TODO(hector): add postprocessing

class DbSchemaFactory(SQLAlchemyFactory[Schema]):
    @staticmethod
    def __generate_top_comments() -> list[SentimentTopComment]:
        return SentimentTopCommentFactory.batch(PublicationSentimentAnalysisSchemaFactory.__faker__.random_int(min=0))

    @staticmethod
    def __generate_from_callable_or_none(callable: Callable, **kwargs) -> Any | None:
        return callable(**kwargs) if PublicationSentimentAnalysisSchemaFactory.__faker__.pybool() else None

    top_positive_comments = Use(__generate_top_comments)
    sentiment_statistics = Use(__generate_from_callable_or_none, SentimentStatisticsFactory.build)
    reactions = Use(
        __generate_from_callable_or_none,
        lambda: {
            SQLAlchemyFactory.__faker__.pystr(min_chars=1): SQLAlchemyFactory.__faker__.pyfloat(min_value=0)
            for _ in range(SQLAlchemyFactory.__faker__.pyint(min_value=0))
        },
    )
    comments_related_to_campaign_percentage = Use(
        __generate_from_callable_or_none, SQLAlchemyFactory.__faker__.pyfloat, min_value=0
    )
    analyzed_comments = Use(SQLAlchemyFactory.__faker__.pyint, min_value=0)

# Pydantic Model Factory

## Example from Meta Graph Api Client
class Account(GraphApiBaseModel):
    instagram_business_account: GraphApiBaseModel | None = None  # It's None when there is an error, not None otherwise

class AccountFactory(ModelFactory[Account]):
    __allow_none_optionals__ = False  # Given that `instagram_business_account` is optional, we are enforcing the creation
