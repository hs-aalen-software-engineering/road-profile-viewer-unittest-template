"""
Unit Tests for the visualization module.

This file contains a single starter unit test for the visualization module.
TODO (exercise): Add more unit tests for `create_dash_app` covering the
layout structure, registered callbacks, and the update_graph callback
behaviour for different angle inputs.
"""

from dash import Dash

from road_profile_viewer.visualization import create_dash_app


def test_create_dash_app_returns_dash_instance():
    """create_dash_app should return a configured Dash application."""
    app = create_dash_app()

    assert isinstance(app, Dash)
