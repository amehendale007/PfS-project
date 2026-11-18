"""Lets the tests import the project's modules (objects, analysis, animate), which live
one folder up, in code/. pytest loads this file before any test module."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
