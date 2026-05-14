"""
lib/ — Custom libraries and utility modules for the ZedPy learning environment.

This package contains reusable helper functions and modules that you can
import into your scripts and notebooks as you learn Python.

Usage:
    from lib import text_utils
    text_utils.slugify("Hello World!")
"""

from . import text_utils

__all__ = ["text_utils"]
