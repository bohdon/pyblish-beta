"""Pyblish package interface

This makes the Pyblish package into an executable, via cli.py

"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from pyblish import cli

if __name__ == "__main__":
    cli.main(obj={}, prog_name="pyblish")
