"""
Unit Tests for the main module.

This file contains a single starter unit test for the main module.
TODO (exercise): Add more unit tests for `main`, e.g. by mocking
`create_dash_app` and verifying that the returned app's `run` method is
invoked exactly once.
"""

import inspect

from road_profile_viewer.main import main


def test_main_takes_no_arguments():
    """main() should be callable with no required arguments."""
    signature = inspect.signature(main)

    assert len(signature.parameters) == 0
