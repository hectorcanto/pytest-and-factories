# Pytest Markers

Markers are a pytest feature that allow you to mark a test with a given set of labels. You can
use the markers to select a subset of tests a run them or exclude them.

You can create your own markers, but pytest come with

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
- `use_fixtures`: usually fixtures are injected as parameter so you can use their returning/yielding
  value, but sometimes you just want fixtures to prepare the environment. In that case you can do
  `@pytest.mark.use_fixtures("mocked_db")` and ignore their yield.

### Plugins markers

- `pytest-ordering`: first, last, second ...
  - these markers are not registered, you have to do it
  - ordering test is a bit antipattern, but it makes sense for smoke tests going first

### Custom markers

I often add a `current` marker, for the tests I'm developing. 

Also, you can set automatic markers based in any condition. I often configure pytest with 
`tests/conftest.py::pytest_configure` to add a marker based on the folder subpath: if `/unit/` then
add the marker unit. Then, tests are organized per domain or app and main test type.

Alternatively, you can `pytest --lf` to run the last failed tests