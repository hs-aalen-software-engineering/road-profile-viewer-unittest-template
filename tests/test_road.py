"""
Unit Tests for the road module.

This file contains a single starter unit test for the road module.
TODO (exercise): Add more unit tests for `generate_road_profile` covering
different `num_points` and `x_max` values, monotonicity of x, expected
shape of y, etc.
"""

from road_profile_viewer.road import generate_road_profile


def test_generate_road_profile_starts_at_origin():
    """The generated road profile should start at (0, 0)."""
    x, y = generate_road_profile(num_points=100, x_max=80)

    assert x[0] == 0
    assert y[0] == 0
