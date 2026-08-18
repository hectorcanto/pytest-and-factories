A typical architecture of tests is AAA as in Arrange, Act, Assert. In python's unitest module
this will be Setup, Test, Assert, TearDown.

The idea is to prepare the environment and input data, launch the system under tests (or SUT) and
assert the result against some expection. After that you may need to do some clean up or teardown

Once you get to very complex tests, this may get overwhelming as it is difficult to track
everything you setup.

Pytest comes with a variety of features that help you manage that and reuse a lot of code. Here
comes fixtures.

With fixtures you can extract away a lot of code from the body of your tests and you can
inject as parameters fixtures that will setup and tear down on their own

```python
@pytest.fixture
def cool_fixture():
   value = setup()
   yield value
   teardown()

def cool_test(cool_fixture):
    result = system_under_test(cool_fixture)
    expected = 5
    assert result ==  expected
```


<!-- TODO(hector): request.add_finalizer -->