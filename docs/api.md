# API

## HassDriver

`appdaemon_testing.HassDriver` provides mocked AppDaemon Hass API methods and
tracks entity state so listeners can be exercised without an AppDaemon runtime.

```python
from appdaemon_testing import HassDriver
```

### `get_mock(meth)`

Returns the `unittest.mock.Mock` for an AppDaemon method such as
`listen_state`, `turn_on`, `turn_off`, or `call_service`.

```python
turn_on = hass_driver.get_mock("turn_on")
turn_on.assert_called_once_with("light.kitchen")
```

### `inject_mocks()`

Monkey-patches methods on `appdaemon.plugins.hass.hassapi.Hass` with the
driver's mock implementations.

### `setup()`

Use this context manager to configure initial state without triggering registered
listeners:

```python
with hass_driver.setup():
    hass_driver.set_state("binary_sensor.motion", "off")

hass_driver.set_state("binary_sensor.motion", "on")
```

### `set_state(entity, state, *, attribute_name="state", previous=None, trigger=None)`

Updates an entity state and invokes matching `listen_state` registrations.

- `attribute_name`: state attribute to update.
- `previous`: optional forced previous value.
- `trigger`: explicitly enable or disable listener invocation. When omitted,
  listeners are suppressed inside `setup()`.

## pytest fixtures

### `hass_driver`

Provides a `HassDriver` instance and patches the AppDaemon base-class methods
for the test.

### `automation_fixture`

Creates an automation fixture from an AppDaemon `Hass` subclass:

```python
from appdaemon_testing.pytest_plugin import automation_fixture


@automation_fixture(MyAutomation, args={"temperature": 21})
def my_automation():
    pass
```

Parameters:

- `App`: AppDaemon `Hass` subclass to instantiate.
- `args`: optional mapping passed to the application.
- `initialize`: whether to call `initialize()`; defaults to `True`.

Direct keyword arguments are also accepted:

```python
@automation_fixture(MyAutomation, temperature=21)
def my_automation():
    pass
```
