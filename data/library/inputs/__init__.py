"""Test inputs of the library problems, one module for each level of the roadmap."""

from . import level0, level1, level2, level3, level4, level5, level6  # noqa: F401  they register
from .common import INPUTS, Inputs

__all__ = ["INPUTS", "Inputs"]
