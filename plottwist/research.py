"""Research tree and unlock logic for Undead Army Builder."""

import json
import os
from units import UNITS


# Load research tree from JSON
def load_research_tree():
    """Load research tree from data/research.json."""
    json_path = os.path.join(os.path.dirname(__file__), 'data', 'research.json')
    with open(json_path, 'r') as f:
        return json.load(f)


RESEARCH_TREE = load_research_tree()


class ResearchSystem:
    """Manages research tree and unit unlocking."""

    def __init__(self):
        """Initialize the research system."""
        # Start with basic units unlocked
        self.unlocked_units = ['skeleton', 'ghost']
        self.unlocked_branches = []

    def is_unlocked(self, unit_type):
        """Check if a unit is unlocked."""
        return unit_type in self.unlocked_units

    def can_unlock(self, unit_type, player_resources):
        """
        Check if a unit can be unlocked based on resources.

        Args:
            unit_type: The unit to check
            player_resources: Dict of available resources

        Returns:
            tuple: (can_unlock: bool, cost: dict)
        """
        if self.is_unlocked(unit_type):
            return False, {}

        # Get unlock cost (same as craft cost for MVP)
        unit_data = UNITS.get(unit_type)
        if not unit_data:
            return False, {}

        cost = unit_data.get('cost', {})

        # Check if player has enough resources
        can_afford = all(
            player_resources.get(resource, 0) >= amount
            for resource, amount in cost.items()
        )

        return can_afford, cost

    def unlock_unit(self, unit_type, player_resources):
        """
        Unlock a unit and deduct resources.

        Args:
            unit_type: The unit to unlock
            player_resources: Dict of available resources (will be modified)

        Returns:
            bool: True if successfully unlocked, False otherwise
        """
        can_unlock, cost = self.can_unlock(unit_type, player_resources)

        if not can_unlock:
            return False

        # Deduct resources
        for resource, amount in cost.items():
            player_resources[resource] -= amount

        # Unlock the unit
        self.unlocked_units.append(unit_type)
        print(f"Unlocked {unit_type}!")

        return True

    def get_branch_units(self, branch_name):
        """
        Get all units in a research branch.

        Args:
            branch_name: Name of the branch (e.g., 'corporeal')

        Returns:
            list: List of unit types in this branch
        """
        branch_data = RESEARCH_TREE.get(branch_name)
        if not branch_data:
            return []

        return branch_data.get('units', [])

    def get_branch_color(self, branch_name):
        """Get the display color for a research branch."""
        branch_data = RESEARCH_TREE.get(branch_name)
        if not branch_data:
            return (255, 255, 255)

        return tuple(branch_data.get('color', [255, 255, 255]))

    def get_branch_name(self, branch_name):
        """Get the display name for a research branch."""
        branch_data = RESEARCH_TREE.get(branch_name)
        if not branch_data:
            return branch_name

        return branch_data.get('name', branch_name)

    def get_all_branches(self):
        """Get list of all research branches."""
        return list(RESEARCH_TREE.keys())

    def get_unlockable_units(self, player_resources):
        """
        Get all units that can currently be unlocked.

        Args:
            player_resources: Dict of available resources

        Returns:
            list: List of unit types that can be unlocked
        """
        unlockable = []

        for unit_type in UNITS.keys():
            if unit_type in ['peasant', 'guard', 'knight']:
                # Skip human units
                continue

            can_unlock, _ = self.can_unlock(unit_type, player_resources)
            if can_unlock:
                unlockable.append(unit_type)

        return unlockable

    def get_locked_units(self):
        """Get all units that are still locked."""
        locked = []

        for unit_type in UNITS.keys():
            if unit_type in ['peasant', 'guard', 'knight']:
                # Skip human units
                continue

            if not self.is_unlocked(unit_type):
                locked.append(unit_type)

        return locked
