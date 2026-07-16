from setuptools import find_packages, setup

setup(
    name="stylematch",
    version="1.0.0",
    description="Rule-based outfit recommendation engine with optional AI styling advice",
    author="Amir",
    packages=find_packages(exclude=["tests"]),
    python_requires=">=3.9",
    install_requires=[],
    extras_require={
        "ai": ["anthropic>=0.40.0"],
        "dev": ["pytest>=8.0.0"],
    },
    entry_points={
        "console_scripts": [
            "stylematch=stylematch.cli:main",
        ],
    },
)
