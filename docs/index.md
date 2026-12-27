# appdaemon-testing

Ergonomic and Pythonic unit testing for AppDaemon apps. Test your Home
Automation applications using the testing tools and patterns you already use.

The pytest plugin supports modern AppDaemon applications and Python 3.14,
including asynchronous initialization and AppDaemon's `AppConfig` constructor.

## Installation

Install the package:

```sh
pip install appdaemon-testing
```

For pytest testing, install pytest and pytest-asyncio:

```sh
pip install appdaemon-testing pytest pytest-asyncio
```

## Writing your first test

This example uses [`pytest`](https://docs.pytest.org/) as the test runner.

Create `tests` and `apps` packages under your AppDaemon configuration
directory:

```text
├── appdaemon.yaml
├── apps
│   ├── __init__.py
│   ├── apps.yaml
│   └── living_room_motion.py
├── dashboards
├── namespaces
└── tests
    ├── __init__.py
    └── test_living_room_motion.py
```

The automation to test is `apps/living_room_motion.py`:

```python
import appdaemon.plugins.hass.hassapi as hass


class LivingRoomMotion(hass.Hass):
    def initialize(self):
        self.listen_state(
            self.on_motion_detected,
            self.args["motion_entity"],
        )

    def on_motion_detected(self, entity, attribute, old, new, kwargs):
        if old == "off" and new == "on":
            for light in self.args["light_entities"]:
                self.turn_on(light)
```

Declare the automation fixture in `tests/test_living_room_motion.py`:

```python
from unittest import mock

from appdaemon_testing.pytest_plugin import automation_fixture
from apps.living_room_motion import LivingRoomMotion


@automation_fixture(
    LivingRoomMotion,
    args={
        "motion_entity": "binary_sensor.motion_detected",
        "light_entities": ["light.1", "light.2", "light.3"],
    },
)
def living_room_motion() -> LivingRoomMotion:
    pass
```

### Test that listeners are registered

```python
def test_callbacks_are_registered(hass_driver, living_room_motion):
    listen_state = hass_driver.get_mock("listen_state")
    listen_state.assert_called_once_with(
        living_room_motion.on_motion_detected,
        "binary_sensor.motion_detected",
    )
```

### Test a state change

```python
def test_lights_are_turned_on_when_motion_detected(
    hass_driver,
    living_room_motion,
):
    with hass_driver.setup():
        hass_driver.set_state("binary_sensor.motion_detected", "off")

    hass_driver.set_state("binary_sensor.motion_detected", "on")

    turn_on = hass_driver.get_mock("turn_on")
    assert turn_on.call_count == 3
    turn_on.assert_has_calls(
        [
            mock.call("light.1"),
            mock.call("light.2"),
            mock.call("light.3"),
        ]
    )
```

State updates made inside `HassDriver.setup()` do not trigger listeners.
Updates made afterward do trigger listeners.

## pytest plugin

The `appdaemon_testing.pytest_plugin` package provides a `hass_driver` fixture
and an `automation_fixture` decorator.

The package is registered as a pytest plugin, so installing
`appdaemon-testing` makes the plugin available automatically.

### Fixture arguments

Automation arguments can be supplied with an `args` mapping:

```python
@automation_fixture(
    LivingRoomMotion,
    args={
        "motion_entity": "binary_sensor.motion_detected",
        "light_entities": ["light.1", "light.2", "light.3"],
    },
)
def living_room_motion() -> LivingRoomMotion:
    pass
```

They can also be supplied as direct keyword arguments:

```python
@automation_fixture(
    LivingRoomMotion,
    motion_entity="binary_sensor.motion_detected",
    light_entities=["light.1", "light.2", "light.3"],
)
def living_room_motion() -> LivingRoomMotion:
    pass
```

Set `initialize=False` when the application initializer should run explicitly
from a test:

```python
@automation_fixture(LivingRoomMotion, initialize=False)
def living_room_motion() -> LivingRoomMotion:
    pass
```

Asynchronous `initialize()` implementations are awaited by the fixture.

See the complete runnable example in the
[example directory](https://github.com/paulwarwicker/appdaemon-testing/tree/develop/example).
