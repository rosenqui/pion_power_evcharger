# Copyright (c) 2026 Eric Rosenquist @rosenqui
"""Button platform for pion_evcharger."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from homeassistant.components.button import ButtonEntity, ButtonEntityDescription

from .entity import PionEvChargerEntity

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from .coordinator import PionEvChargerDataUpdateCoordinator
    from .data import PionEvChargerChargeSettings, PionEvChargerConfigEntry, PionEvChargerDeviceData

ENTITY_DESCRIPTIONS = (
    ButtonEntityDescription(
        key="start_charge",
        name="Start charging",
        translation_key="start_charge",
    ),
    ButtonEntityDescription(
        key="stop_charge",
        name="Stop charging",
        translation_key="stop_charge",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,  # noqa: ARG001 Unused function argument: `hass`
    entry: PionEvChargerConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the button platform."""
    async_add_entities(
        PionEvChargerButton(
            coordinator=entry.runtime_data.coordinator,
            charge_settings=entry.runtime_data.charge_settings,
            entity_description=entity_description,
        )
        for entity_description in ENTITY_DESCRIPTIONS
    )


class PionEvChargerButton(PionEvChargerEntity, ButtonEntity):
    """Button entity for starting or stopping charging."""

    entity_description: ButtonEntityDescription

    def __init__(
        self,
        coordinator: PionEvChargerDataUpdateCoordinator,
        charge_settings: PionEvChargerChargeSettings,
        entity_description: ButtonEntityDescription,
    ) -> None:
        """Initialize the button entity."""
        super().__init__(coordinator, entity_description.key)
        self.entity_description = entity_description
        self._charge_settings = charge_settings

    async def async_press(self) -> None:
        """Start or stop charging."""
        device_data = cast("PionEvChargerDeviceData", self.coordinator.data)
        if self._key == "start_charge":
            await device_data.device.start_charging(
                current=self._charge_settings.current,
                duration_hours=self._charge_settings.duration,
            )
        else:
            await device_data.device.stop_charging()
