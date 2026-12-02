# Copyright (c) 2026 Eric Rosenquist @rosenqui
"""Number platform for pion_evcharger."""

from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.components.number import NumberEntityDescription, NumberMode, RestoreNumber
from homeassistant.const import UnitOfElectricCurrent, UnitOfTime

from .entity import PionEvChargerEntity

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from .coordinator import PionEvChargerDataUpdateCoordinator
    from .data import PionEvChargerChargeSettings, PionEvChargerConfigEntry

ENTITY_DESCRIPTIONS = (
    NumberEntityDescription(
        key="charge_current",
        name="Charge current",
        icon="mdi:current-ac",
        native_min_value=6,
        native_max_value=40,
        native_step=1,
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        mode=NumberMode.SLIDER,
        translation_key="charge_current",
    ),
    NumberEntityDescription(
        key="charge_duration",
        name="Charge duration",
        icon="mdi:timer-sand",
        native_min_value=1,
        native_max_value=24,
        native_step=1,
        native_unit_of_measurement=UnitOfTime.HOURS,
        mode=NumberMode.SLIDER,
        translation_key="charge_duration",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,  # noqa: ARG001 Unused function argument: `hass`
    entry: PionEvChargerConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the number platform."""
    async_add_entities(
        PionEvChargerNumber(
            coordinator=entry.runtime_data.coordinator,
            charge_settings=entry.runtime_data.charge_settings,
            entity_description=entity_description,
        )
        for entity_description in ENTITY_DESCRIPTIONS
    )


class PionEvChargerNumber(PionEvChargerEntity, RestoreNumber):
    """Number entity for selecting charging settings."""

    entity_description: NumberEntityDescription

    def __init__(
        self,
        coordinator: PionEvChargerDataUpdateCoordinator,
        charge_settings: PionEvChargerChargeSettings,
        entity_description: NumberEntityDescription,
    ) -> None:
        """Initialize the number entity."""
        super().__init__(coordinator, entity_description.key)
        self.entity_description = entity_description
        self._charge_settings = charge_settings
        self._attr_native_min_value = entity_description.native_min_value
        self._attr_native_max_value = entity_description.native_max_value
        self._attr_native_step = entity_description.native_step
        self._attr_native_unit_of_measurement = entity_description.native_unit_of_measurement
        self._attr_mode = entity_description.mode
        self._attr_native_value = float(self._setting_value)

    @property
    def _setting_value(self) -> int:
        """Return the setting represented by this number entity."""
        if self._key == "charge_current":
            return self._charge_settings.current
        return self._charge_settings.duration

    def _set_setting_value(self, value: float) -> None:
        """Update the setting represented by this number entity."""
        if self._key == "charge_current":
            self._charge_settings.current = round(value)
        else:
            self._charge_settings.duration = round(value)

    async def async_added_to_hass(self) -> None:
        """Restore the setting after Home Assistant restarts."""
        await super().async_added_to_hass()
        if (last_data := await self.async_get_last_number_data()) is None or last_data.native_value is None:
            return
        if self.native_min_value <= last_data.native_value <= self.native_max_value:
            self._attr_native_value = last_data.native_value
            self._set_setting_value(last_data.native_value)

    async def async_set_native_value(self, value: float) -> None:
        """Store an updated charge setting."""
        self._attr_native_value = value
        self._set_setting_value(value)
        self.async_write_ha_state()
