from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..world import World

from .. import regions
from .location_container import LocationContainer
from .location_registry import Location

# The Light of Dawn, the quest that teaches Death Gate. It is not in quests.json, so it is no quest location of its own.
LIGHT_OF_DAWN_QUEST_ID = 12801


class EbonHoldContainer(LocationContainer[Location]):
    """The Light of Dawn's check, holding Death Gate for a death knight playing its intro. It is always a location, whatever
    the questsanity, and the module sends it like a quest's: QuestsContainer lists it in the quests' slot data."""

    def get_locations(self, world: "World") -> list[tuple[str, Location]]:
        return [(regions.EBON_HOLD, LIGHT_OF_DAWN)] if world.plays_ebon_hold() else []


EBON_HOLD_CONTAINER = EbonHoldContainer()

# Registered after every other location, so adding it shifted no location's id
LIGHT_OF_DAWN = Location("Quest: The Light of Dawn (Death Knight)")
EBON_HOLD_CONTAINER.add(LIGHT_OF_DAWN)
