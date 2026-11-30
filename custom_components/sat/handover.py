"""Explicit release target. Embedded OTGW SAT needs a separate ownership adapter.

No entity discovery, firmware switch or raw user-provided commands are accepted.
A wall-thermostat release is not an acknowledgement that another controller runs.
"""
from enum import StrEnum

CONF_HANDOVER = "hodko_boiler_handover"


class Handover(StrEnum):
    DISABLED = "disabled"
    WALL_THERMOSTAT = "wall_thermostat"


def handover_mode(options, transport):
    mode = Handover(options.get(CONF_HANDOVER, Handover.DISABLED))
    if mode != Handover.DISABLED and transport not in ("mqtt_opentherm", "serial"):
        raise ValueError("Thermostat handover requires an OpenTherm gateway")
    return mode
