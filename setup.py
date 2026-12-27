from setuptools import setup, find_packages

with open("README.md") as f:
    readme = f.read()

tests_require = ["pytest"]

setup(
    name="appdaemon-testing",
    description="Utilities for testing AppDaemon applications",
    long_description=readme,
    long_description_content_type="text/markdown",
    author="Nick Whyte",
    author_email="nick@nickwhyte.com",
    url="https://github.com/nickw444/appdaemon-testing",
    entry_points={"pytest11": ["appdaemon_testing = appdaemon_testing.pytest_plugin"]},
    install_requires=[
        "appdaemon",
        "pytest",
        "pytest-asyncio",
    ],
    setup_requires=["pytest-runner"],
    extras_require={"pytest": ["pytest"]},
    license="MIT",
    classifiers=["Framework :: Pytest"],
    packages=find_packages(exclude=("appdaemon_testing_tests",)),
)
