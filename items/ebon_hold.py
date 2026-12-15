from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..world import World

from BaseClasses import ItemClassification

from .item_container import ItemContainer
from .item_registry import Item

DEATH_GATE_SPELL_ID = 50977


class EbonHoldContainer(ItemContainer[Item]):
    """Death Gate, for a death knight playing its intro: the core keeps it in the Ebon Hold until it knows the spell, so
    the multiworld holds the spell back and hands it over at the end of the questline, opening the way out to the logic too.
    """

    def place_locked_items(self, world: "World") -> None:
        if not world.plays_ebon_hold():
            return

        from ..locations.ebon_hold import LIGHT_OF_DAWN

        world.get_location(LIGHT_OF_DAWN.name).place_locked_item(world.create_item(DEATH_GATE.name))


EBON_HOLD_CONTAINER = EbonHoldContainer()

# Registered after every other item, so adding it shifted no item's id
DEATH_GATE = Item("Death Gate", ItemClassification.progression)
EBON_HOLD_CONTAINER.add(DEATH_GATE)
