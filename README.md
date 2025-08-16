
This repository has examples of different test artifacts and techniques, mostly with pytest,
in the most usual situations like API frameworks and Database interaction.

Additionally, it has some examples with factories or Mother Objects that are useful for these
situations.

**WIP**: this repository is a work in progress but it has many working examples. Some of this
work comes from previous repositories, which, while being old, are all working examples.

If you have interest in any particular please reach through the issues

<!-- TODO use template README --> 

## In this repository

* Usage of useful libraries and techniques
* Examples of test techniques
  * Test doubles and mocks
  * Monkeypatching
  * Log capture
  * Generate synthetic data programaticaly (with factories)
* Advance usages for:
  * pydantic
  * fastapi
  * sqlalchemy


# Glossary


## Test doubles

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

  
## Fixtures

Fixtures is a broad term that will appear often in testing, including Python and pytest.
Pytest calls fixtures the mechanism, usually functions, to create fixtures

- `fixtures`: Fixtures are all the things you place "around" a test to make it work. Fixtures
  can be services, pre-existing data in some storage, a given state, or input data
  pytest has fixtures that are functions (usually) that set the environment before


### Pytest fixture

Pytest fixtures are usually functions that provide a change in the environment for a given test.
We usually divide these changes in parts to be able to compose

Pytest fixture system is highly modular and flexible if used right:
- fixture can be reused on a function, class, module or session based, meaning that they will be
  created once and not cleared until the scope ends. This is specially important for artifacts
  that are expensive to create, like database connection and sessions.

# Documentation


## Previous talks and slides

- [Effective testing with Pytest (Slides), 2022]https://www.slideshare.net/slideshow/effective-testing-withpytest/250366067
- [Testing efectivo con Pytest (Slides-Spanish), 2022]https://www.slideshare.net/slideshow/testing-efectivo-con-pytest/250354955
- [Fixtures and Factories with Python and FactoryBoy (Slides), 2023](https://www.slideshare.net/slideshow/fixtures-and-factories-with-python-factoryboyfactoryboy_hectorcanto-pdf/271915120)

## Previous repositories


- [pytest-samples by Hector Canto at Github.com, 2021-2024]https://github.com/hectorcanto/pytest-samples
- [factory-boy talk](https://github.com/hectorcanto/factoryboy_talk_2023)
- [Gist snippets with pytest examples](https://gist.github.com/hectorcanto/40a7ecbd9e02b0550840f850165bc162)


## Related articles

# Test

## Running

`poetry run pytest`

## Recommend libraries and Plugins

With `pytest` comes a long list of nice plugins, most of them which have been there for a lot of
years so they are battle-tested

## Quick list

- faker
- polyfactory or factory-boy
- time-machine or freezegun (pytest-freezer)
- pytest-mock
- httpx and respx_mock

<!-- TODO move to docs Pytest guide or to a separate repo or subrepo -->
## Markers

Markers are a pytest feature that allow you to mark a test with a given set of labels. You can
use the markers to select

Internally pytest set some markers on its own that can be used to select a subset of tests from
the suite like `failed` or `slow`

I usually organize tests in folders by domain and type (like users or auth + unit or integration)
This way I

For test types I usually divide:
- smoke: aka sanity checks, small tests with litlle logic to ensure the basics work
- unit: classic unit tests
- integration: depends on some real (but local) service, usually a Docker container
- instrumented: tests that hit a real service, internal or not, usually skipped by default

### Cool markers

- `xfail`: this is a test that runs but it is expected to fail, I use them when I cannot fix some bug and I
  want to keep the test, or when I broke a test due to some lateral change, and I just want to
  keep going after spending a lot of time (yes, it happens)
- `skip`: similar to xfail, but it doesn't run, I use it when I'm half way a test and a just want to
  have a clean run for some reason. Also, I leave skipped test when I want to exemplify something
  but it doesn't work yet.
  You can add a skip `reason` for the future reader (it might be you)


### Time manipulation

- freezegun and pytest-freezer
- ⭐ [time-machine]()
  - I highly recommend `time-machine` over `freezegun` since it way more lighter than others as it
    works at the C level of CPython.
