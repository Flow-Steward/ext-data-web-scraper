import pytest

from handlers.settings import run_inputs_layer


@pytest.mark.parametrize(
    "inputs, expected",
    [({}, True), ({"ignore_robots": None}, True), ({"ignore_robots": False}, True),
     ({"respect_robots": False}, True), ({"ignore_robots": True}, False)],
)
def test_only_explicit_positive_opt_in_can_disable_robots(inputs, expected):
    assert run_inputs_layer(inputs, []) == {"respect_robots": expected}
