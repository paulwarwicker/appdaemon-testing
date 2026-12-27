import pytest

from appdaemon_testing import HassDriver


@pytest.fixture
def hass_driver() -> HassDriver:
    driver = HassDriver()
    return driver
