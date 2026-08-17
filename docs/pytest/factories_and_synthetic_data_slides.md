## Concepts

- Mother factory
  - Object factory or just factory
- Fixtures and synthetic data

## Tech

- PolyFactory
- FactoryBoy
- Faker

## Usage

- Pydantic models
- SQLAlchemy objects
  - create, flush or commit
- Dataclasses, dicts, and more

## Goals

- Make testing easier
- Reduce (test) code
- Make better fixtures

## Advanced usages

- Make your own faker provider
- Fix the seed (determinism)
- Nested objects

## Not covered

- faker CLI
- create our own locales
- install faker plugins

## Caveats

- internal `__faker__` is a mess
- random seed causes non-deterministic tests