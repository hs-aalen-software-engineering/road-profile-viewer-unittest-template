"""
Unit Tests for the geometry module.

This file contains a single starter unit test for the geometry module.
TODO (exercise): Add more unit tests to cover additional behaviours and
edge cases of `calculate_ray_line` and `find_intersection` (e.g. vertical
rays, rays that miss the road, rays going upward, etc.).
"""

from road_profile_viewer.geometry import calculate_ray_line


def test_calculate_ray_line_returns_two_points():
    """A horizontal ray should return two x and two y coordinates."""
    x_ray, y_ray = calculate_ray_line(angle_degrees=0.0)

    assert len(x_ray) == 2
    assert len(y_ray) == 2
