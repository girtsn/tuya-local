"""Temperature API regression from actual HA config-entry setup qualification."""

from unittest.mock import Mock

import pytest
from homeassistant.components.climate import ClimateEntity
from homeassistant.const import UnitOfTemperature

from custom_components.tuya_local.climate import TuyaLocalClimate


def climate(unit):
    """Build cached synthetic DPS values; no LAN connection or device write."""
    subject = TuyaLocalClimate.__new__(TuyaLocalClimate)
    subject._device = Mock()
    subject._unit_dps = None
    subject._temperature_dps = Mock(unit=unit)
    subject._temperature_dps.get_value.return_value = 23.5
    subject._current_temperature_dps = Mock(unit=unit, suggested_display_precision=None)
    subject._current_temperature_dps.get_value.return_value = 21.25
    subject._temp_high_dps = Mock(unit=unit)
    subject._temp_high_dps.get_value.return_value = 25.0
    subject._temp_low_dps = Mock(unit=unit)
    subject._temp_low_dps.get_value.return_value = 18.0
    return subject


@pytest.mark.parametrize(
    ("unit", "expected"),
    [
        ("C", UnitOfTemperature.CELSIUS),
        ("F", UnitOfTemperature.FAHRENHEIT),
        (None, UnitOfTemperature.CELSIUS),
    ],
)
def test_temperature_interfaces_preserve_units_values_and_ranges(unit, expected):
    subject = climate(unit)
    assert subject.native_temperature_unit == expected
    assert subject.native_current_temperature == 21.25
    assert subject.native_target_temperature == 23.5
    assert subject.native_target_temperature_high == 25.0
    assert subject.native_target_temperature_low == 18.0
    if not hasattr(ClimateEntity, "native_temperature_unit"):
        assert subject.temperature_unit == expected
        assert subject.current_temperature == 21.25
        assert subject.target_temperature == 23.5
        assert subject.target_temperature_high == 25.0
        assert subject.target_temperature_low == 18.0
    else:
        # Core owns native/display conversion when its newer API exists.
        assert "temperature_unit" not in TuyaLocalClimate.__dict__
        assert "current_temperature" not in TuyaLocalClimate.__dict__


def test_unavailable_measurement_stays_missing():
    subject = climate("C")
    subject._current_temperature_dps.get_value.return_value = None
    assert subject.native_current_temperature is None
    if not hasattr(ClimateEntity, "native_temperature_unit"):
        assert subject.current_temperature is None


def test_live_unit_dps_still_takes_precedence():
    subject = climate("C")
    subject._unit_dps = Mock()
    subject._unit_dps.get_value.return_value = "F"
    assert subject.native_temperature_unit == UnitOfTemperature.FAHRENHEIT
    if not hasattr(ClimateEntity, "native_temperature_unit"):
        assert subject.temperature_unit == UnitOfTemperature.FAHRENHEIT
