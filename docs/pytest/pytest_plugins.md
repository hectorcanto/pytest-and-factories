
## Synthetic data and fixtures

- faker
- factory-boy
- polyfactory

Soon in your path to create synthetic data you will need a programmatic way to do it. Apart from
copying data from real services (which is fine) there are a few libraries that help you create
data fixtures in bulk.

For more information about fixtures, go to:
- [factories](factories_and_synthetic_data_slides.md)
- [pytest fixtures](pytest_fixtures.md)

These days I work a lot with pydantic so after years working with FactoryBoy I switched to
polyfactory which is a better match to Pydantic models. Additionally, PolyFactory also has
a good support for SQLAlchemy so it covers my most basic needs.

Bottom line, both rely on `faker` and other modules and libraries like `random`, so the essence
is the same.

## Time manipulation

- freezegun and pytest-freezer
- ⭐ [time-machine](https://github.com/adamchainz/time-machine)
  - I highly recommend `time-machine` over `freezegun` since it way more lighter than others as it
    works at the C level of CPython.

Additionally, there are many Python libraries that work in a more human way a will give you
a better "time" experience:

- humanize: to prompt time differences
- timeago: to manipulate time with intervals

