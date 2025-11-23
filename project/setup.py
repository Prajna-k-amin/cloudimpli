"""
Setup script for FBME prototype.
"""

from setuptools import setup, find_packages

setup(
    name="fbme",
    version="0.1.0",
    description="FBME (Franking Broadcast Matchmaking Encryption) Prototype",
    author="FBME Team",
    packages=find_packages(),
    install_requires=[
        "cryptography>=41.0.0",
        "pycryptodome>=3.19.0",
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)



