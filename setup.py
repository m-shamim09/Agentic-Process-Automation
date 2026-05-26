#!/usr/bin/env python3

"""Set up"""

from setuptools import find_packages
from setuptools import setup


setup(
    name="aetheris",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)
