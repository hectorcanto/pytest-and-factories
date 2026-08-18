# Pytest Fixtures

## Features

- Reusable: `scope={function, class, module, session}`
- Parameterizable
- Lazy import with `conftest` 
- Maintainability (less code)

## Tips

- place most fixtures in the outermost scope
- use scopes to reduce fixture creations
- `pytest --fixtures`

## Goal

- create once, use many times
- avoid copy-pasting
- tests as second-class citizen

## Caution

- Don't modify shared fixtures
- You can overload fixtures (integration vs unit)

## DB fixtures

- There are other tools to place fixtures
- `testcontainers`
- Django `loaddata`/`dumpdata`
- Docker images, volumes. SQL scripts
  - but generate them programatically from models
- Consider migrations

## How to parametrize

- `pytest.fixture(params=[])`
- `indirect=True`

## Async scopes

- fixture scopes are not async scopes
- pytest_asyncion.fixture have `scope` and `loop_scope`
  - by default `function` scope and `function` loop_scope
- so ... tests need to live in the same loop_scope as the fixtures

## Coding tips

- `@pytest.fixture(name="my_fixture)` to avoid IDE warning
- `pytestmark = [pytest.mark.my_marker]` for module or class markers
- `@pytest.fixture(autouse=True)` to activa a fixture without referring it 
  - remember loading is lazy
- `@pytest.mark.usefixtures` when you don't need it as a test parameter

## Use fixtures example

```python
@pytest.mark.usefixtures("db_admin")
def test_user_exists(user_repo):
   assert user_repo.get_user(1).role == "admin"
```


## Continuation

- for more reusability go to [factories](factories_and_synthetic_data_slides.md)
