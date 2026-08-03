import pytest


@pytest.mark.parametrize(
    "value, result", [(2, 4), (100, 200), (0, 0), (-2, 4)]
)
def test_parameterized(value, result):
    assert value * 2 == result


"""Same as above but with specific test name
tests will be called test_parametrized_2[positive] and so on"""
@pytest.mark.parametrize(
    "value, result",
    [(2, 4), (100, 200), (0, 0), (-2, 4)],
    ids=["positive", "large", "zero", "negative"],
)
def test_parameterized_2(value, result):
    assert value * 2 == result


"""Same as above but with a more convenient syntax"""
@pytest.mark.parametrize(
    "value, result",
    [
        pytest.param(2, 4, id="positive"),
        pytest.param(100, 200, id="large"),
        pytest.param(0, 0, id="zero"),
        pytest.param(-2, 4, id="negative"),
    ],
)
def test_parameterized_3(value, result):
    assert value * 2 == result