import logging

from pydantic import (
    BaseModel,
    Field,
)
from pydantic_settings import BaseSettings


class BasicSettings(BaseSettings):
    log_level: int | str = Field(default=logging.INFO, validation_alias="APP_LOG_LEVEL")

    # TOD0, pass to INFO or 10



class Settings(BaseSettings):
    pass

# TODO: add tricks for lazy loading from CLI
def get_settings():
    return Settings()