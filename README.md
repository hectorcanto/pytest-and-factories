# Testing and factory with pytest and polyfactory

**This is a WIP (Work in Progress) although many tests are functional**

This repository has examples of different test artifacts and techniques, mostly with pytest,
in the most usual situations like API frameworks and Database interaction.

Additionally, it has some examples with Factories or Mother Objects that are useful for these
situations.

If you have interest in any particular please reach through the issues.

<!-- TODO use template README --> 

# Index

<!-- TODO [[TOC]] -->

In this repository

* Usage of useful libraries and techniques
* Examples of test techniques
  * Test doubles and mocks
  * Monkeypatching
  * Log capture
  * Generate synthetic data programmaticaly (with factories)
* Advance usages for:
  * pydantic
  * fastapi
  * sqlalchemy

# Architecture

## Test stack 

- pytest
- faker
- polyfactory or factory-boy
- time-machine or freezegun (pytest-freezer)
- pytest-asyncio
- pytest-mock
- httpx and respx_mock
- pytest-env
- deepdiff
- delayed-assert
- pytest-ordering: run sanity and smoke tests first

# Documentation

## Previous repositories

- [pytest-samples by Hector Canto at Github.com, 2021-2024]https://github.com/hectorcanto/pytest-samples
- [factory-boy talk](https://github.com/hectorcanto/factoryboy_talk_2023)
- [Gist snippets with pytest examples](https://gist.github.com/hectorcanto/40a7ecbd9e02b0550840f850165bc162)


## Glossary

### Test doubles

In Python, it is usual to use the term 'mock' for any type of test double and that's not
solidary to the usual vocabulary. The right term is test 'double', and mocks are just a
kind of double. A nice article about this 
is [Test Double by Martin Fowler](https://martinfowler.com/bliki/TestDouble.html)

For this section, anytime we say function it refers to method too (unless specified) and any
time we say object, well is an object (everything in python is an object, right?) but we
might be referring to a native type, a class, or a instance of any of the two.


- `double`: any artifact that replace a production element (service, object, function)
- `mock`: pre-programmed expectation in a given function or object
- `dummy`: replacement that are never called, they are there just to fill spaces in parameter lists
- `stub`: objects that provide canned answers just for the tests
- `fake`: working implementation but with some shortcut not suitible for production, a usual example
- `spies`: spies are artifacts that record information. In `unitest.mock` all mock are spies but
  you can also 

  
### Fixtures

Fixtures is a broad term that will appear often in testing, including Python and pytest.
Pytest calls fixtures the mechanism, usually functions, to create fixtures

- `fixtures`: Fixtures are all the things you place "around" a test to make it work. Fixtures
  can be services, pre-existing data in some storage, a given state, or input data
  pytest has fixtures that are functions (usually) that set the environment before


#### Pytest fixture

Pytest fixtures are usually functions that provide a change in the environment for a given test.
We usually divide these changes in parts to be able to compose

Pytest fixture system is highly modular and flexible if used right:
- fixture can be reused on a function, class, module or session based, meaning that they will be
  created once and not cleared until the scope ends. This is specially important for artifacts
  that are expensive to create, like database connection and sessions.


## Previous talks and slides

- [Effective testing with Pytest (Slides), 2022]https://www.slideshare.net/slideshow/effective-testing-withpytest/250366067
- [Testing efectivo con Pytest (Slides-Spanish), 2022]https://www.slideshare.net/slideshow/testing-efectivo-con-pytest/250354955
- [Fixtures and Factories with Python and FactoryBoy (Slides), 2023](https://www.slideshare.net/slideshow/fixtures-and-factories-with-python-factoryboyfactoryboy_hectorcanto-pdf/271915120)
- [Keep your repo clean, 2020](https://www.slideshare.net/slideshow/keep-your-repo-clean/194748536)

## Related articles

# Code

## Set up

```shell
pipx inject poetry2 poetry-plugin-shell
poetry install --with dev
poetry self add poetry-plugin-shell
```

# Test

## Running

`poetry run pytest`

## Recommend libraries and Plugins

With `pytest` comes a long list of nice plugins, most of them which have been there for a lot of
years so they are battle-tested. Here is a quick list of the ones I usually use recommend.

More details for each plugin at [pytest guide: plugins](docs/pytest/pytest_plugins.md)


<!-- TODO move to docs Pytest guide or to a separate repo or subrepo -->

## Cool features

Pytest come with a lot of cool features that really pay off in the long term.
In the "Pytest guide" you can find articles about:
- markers
- fixtures (as in pytest-fixtures)



# Maintenance

## Test maintenance

- Place common fixture in conftest preferentially
- Place each test in their domain and test type like users.integration or users.unit