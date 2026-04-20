import pytest
from main import sort


# ──────────────────────────────────────────────
# STANDARD packages
# ──────────────────────────────────────────────


def test_standard_small_package():
    """Tiny, light package → STANDARD."""
    assert sort(10, 10, 10, 1) == "STANDARD"


def test_standard_boundary_below_volume():
    """Volume just under 1_000_000 and all dims < 150 → STANDARD."""
    assert sort(99, 100, 100, 19) == "STANDARD"


# ──────────────────────────────────────────────
# SPECIAL – bulky only
# ──────────────────────────────────────────────


def test_special_bulky_by_exact_volume():
    """Volume exactly 1_000_000 cm³ → SPECIAL."""
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_special_bulky_by_volume_above():
    """Volume clearly above threshold → SPECIAL."""
    assert sort(200, 100, 100, 10) == "SPECIAL"


def test_special_bulky_by_width_threshold():
    """Width exactly 150 cm → SPECIAL."""
    assert sort(150, 10, 10, 10) == "SPECIAL"


def test_special_bulky_by_height_threshold():
    """Height exactly 150 cm → SPECIAL."""
    assert sort(10, 150, 10, 10) == "SPECIAL"


def test_special_bulky_by_length_threshold():
    """Length exactly 150 cm → SPECIAL."""
    assert sort(10, 10, 150, 10) == "SPECIAL"


# ──────────────────────────────────────────────
# SPECIAL – heavy only
# ──────────────────────────────────────────────


def test_special_heavy_exact_threshold():
    """Mass exactly 20 kg, small package → SPECIAL."""
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_special_heavy_above_threshold():
    """Mass well above 20 kg, small package → SPECIAL."""
    assert sort(10, 10, 10, 50) == "SPECIAL"


# ──────────────────────────────────────────────
# REJECTED – both heavy and bulky
# ──────────────────────────────────────────────


def test_rejected_bulky_by_volume_and_heavy():
    """Volume >= 1_000_000 AND mass >= 20 → REJECTED."""
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_rejected_bulky_by_dimension_and_heavy():
    """Single dim >= 150 AND mass >= 20 → REJECTED."""
    assert sort(200, 10, 10, 25) == "REJECTED"


def test_rejected_all_thresholds_exceeded():
    """All thresholds exceeded → REJECTED."""
    assert sort(200, 200, 200, 50) == "REJECTED"


# ──────────────────────────────────────────────
# Float inputs
# ──────────────────────────────────────────────


def test_float_dimensions_standard():
    """Float values below all thresholds → STANDARD."""
    assert sort(9.9, 9.9, 9.9, 1.5) == "STANDARD"


def test_float_volume_exact_threshold():
    """Float dimensions whose product is exactly 1_000_000 → SPECIAL."""
    assert sort(100.0, 100.0, 100.0, 5.0) == "SPECIAL"


# ──────────────────────────────────────────────
# Edge / boundary values
# ──────────────────────────────────────────────


def test_zero_dimensions():
    """All-zero dimensions → volume 0, mass 0 → STANDARD."""
    assert sort(0, 0, 0, 0) == "STANDARD"


def test_dim_just_below_150():
    """Dimension 149.9 cm → not bulky by dimension alone."""
    assert sort(149.9, 10, 10, 1) == "STANDARD"


def test_mass_just_below_20():
    """Mass 19.9 kg → not heavy."""
    assert sort(10, 10, 10, 19.9) == "STANDARD"


# ──────────────────────────────────────────────
# Invalid inputs
# ──────────────────────────────────────────────


def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        sort("10", 10, 10, 10)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        sort(None, 10, 10, 10)


def test_negative_dimension_raises_value_error():
    with pytest.raises(ValueError):
        sort(-1, 10, 10, 10)


def test_negative_mass_raises_value_error():
    with pytest.raises(ValueError):
        sort(10, 10, 10, -5)
