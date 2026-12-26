from __future__ import annotations

import math

import pytest

from game.validation import (
    boolean,
    integer,
    mapping,
    number,
    require_keys,
    require_string_values,
    sequence,
    string_sequence,
    text,
)


def test_number_accepts_finite_values_and_bounds():
    assert number(3, "x") == 3.0
    assert number(2.5, "x", minimum=1, maximum=3) == 2.5
    with pytest.raises(ValueError):
        number(0.5, "x", minimum=1)
    with pytest.raises(ValueError):
        number(4, "x", maximum=3)


@pytest.mark.parametrize("value", [True, "3", None, [3]])
def test_number_rejects_non_numbers(value):
    with pytest.raises(ValueError):
        number(value, "x")


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf])
def test_number_rejects_non_finite_values(value):
    with pytest.raises(ValueError):
        number(value, "x")


def test_integer_rejects_bool_and_fraction():
    assert integer(3, "x", minimum=1, maximum=4) == 3
    with pytest.raises(ValueError):
        integer(True, "x")
    with pytest.raises(ValueError):
        integer(3.0, "x")
    with pytest.raises(ValueError):
        integer(0, "x", minimum=1)


def test_boolean_and_text_validation():
    assert boolean(False, "x") is False
    with pytest.raises(ValueError):
        boolean(0, "x")
    assert text(" ok ", "x") == " ok "
    with pytest.raises(ValueError):
        text("   ", "x")
    assert text("", "x", allow_empty=True) == ""


def test_mapping_and_sequence_shape():
    assert mapping({"a": 1}, "x") == {"a": 1}
    assert mapping({}, "x", non_empty=False) == {}
    with pytest.raises(ValueError):
        mapping([], "x")
    with pytest.raises(ValueError):
        mapping({}, "x")

    assert sequence([1], "x") == [1]
    assert sequence([], "x", non_empty=False) == []
    with pytest.raises(ValueError):
        sequence({}, "x")


def test_string_sequence_checks_every_item():
    assert string_sequence(["a", "b"], "x") == ["a", "b"]
    assert string_sequence([], "x", non_empty=False) == []
    with pytest.raises(ValueError):
        string_sequence(["a", ""], "x")
    with pytest.raises(ValueError):
        string_sequence(["a", 2], "x")


def test_require_keys_reports_missing_fields():
    require_keys({"a": 1, "b": 2}, ("a",), "x")
    with pytest.raises(ValueError, match="b"):
        require_keys({"a": 1}, ("a", "b"), "x")


def test_require_string_values_can_allow_empty():
    require_string_values({"a": "x"}, "x")
    with pytest.raises(ValueError):
        require_string_values({"a": ""}, "x")
    require_string_values({"a": ""}, "x", allow_empty=True)
