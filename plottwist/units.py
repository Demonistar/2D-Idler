"""Unit definitions and combat logic for Undead Army Builder."""

import json
import os


# Load unit definitions from JSON
def load_units():
    """Load unit definitions from data/units.json."""
    json_path = os.path.join(os.path.dirname(__file__), 'data', 'units.json')
    with open(json_path, 'r') as f:
        return json.load(f)


UNITS = load_units()


class BattleUnit:
    """Represents a unit instance in battle."""

    def __init__(self, unit_type, team, x, y):
        """
        Initialize a battle unit.

        Args:
            unit_type: Type of unit (e.g., 'skeleton', 'peasant')
            team: 'undead' or 'human'
            x: Initial x position
            y: Initial y position
        """
        self.type = unit_type
        self.team = team
        self.x = x
        self.y = y

        # Load stats from UNITS definition
        unit_data = UNITS[unit_type]
        self.max_hp = unit_data['hp']
        self.hp = self.max_hp
        self.damage = unit_data['damage']
        self.speed = unit_data['speed']
        self.fear_aura = unit_data.get('fear_aura', 0)

        # Combat state
        self.target = None
        self.alive = True

    def move(self, battle_units):
        """Move towards enemy units."""
        if not self.alive:
            return

        # Determine direction based on team
        if self.team == 'undead':
            self.x += self.speed
        else:  # human
            self.x -= self.speed

    def check_collision(self, other_units):
        """
        Check for collision with enemy units.

        Returns:
            BattleUnit or None: The enemy unit this unit collides with
        """
        if not self.alive:
            return None

        collision_range = 20  # pixels

        for unit in other_units:
            if not unit.alive or unit.team == self.team:
                continue

            # Check if units are close enough to collide
            distance = abs(self.x - unit.x)
            if distance < collision_range:
                return unit

        return None

    def attack(self, target):
        """Attack a target unit."""
        if not self.alive or not target.alive:
            return False

        # Deal damage to target
        target.hp -= self.damage

        # Check if target died
        if target.hp <= 0:
            target.alive = False
            target.hp = 0
            return True  # Target killed

        return False  # Target still alive

    def take_damage(self, damage):
        """Take damage from an attack."""
        self.hp -= damage
        if self.hp <= 0:
            self.alive = False
            self.hp = 0

    def get_color(self):
        """Get the display color for this unit based on type."""
        # Undead units - various colors
        if self.type == 'skeleton':
            return (200, 200, 200)  # White/gray
        elif self.type == 'ghost':
            return (150, 150, 220)  # Light blue
        elif self.type == 'zombie':
            return (100, 150, 100)  # Green
        elif self.type == 'ghoul':
            return (150, 100, 100)  # Dark red
        elif self.type == 'specter':
            return (100, 100, 200)  # Blue
        elif self.type == 'shadow':
            return (50, 50, 50)  # Dark gray
        elif self.type == 'gravehound':
            return (150, 120, 80)  # Brown
        elif self.type == 'bone_wolf':
            return (180, 150, 100)  # Light brown
        elif self.type == 'wight':
            return (100, 50, 150)  # Purple
        elif self.type == 'lich':
            return (150, 50, 200)  # Bright purple
        elif self.type == 'bone_totem':
            return (200, 180, 100)  # Yellow-ish
        elif self.type == 'golem':
            return (150, 150, 150)  # Gray
        # Human units - red tones
        elif self.type == 'peasant':
            return (200, 100, 100)  # Light red
        elif self.type == 'guard':
            return (200, 50, 50)  # Red
        elif self.type == 'knight':
            return (150, 0, 0)  # Dark red
        else:
            return (255, 255, 255)  # Default white


class CombatSystem:
    """Manages combat between undead and human units."""

    def __init__(self):
        """Initialize the combat system."""
        self.units = []
        self.combat_active = False

    def spawn_unit(self, unit_type, team):
        """
        Spawn a new unit in battle.

        Args:
            unit_type: Type of unit to spawn
            team: 'undead' or 'human'
        """
        # Spawn position based on team
        if team == 'undead':
            x = 50
        else:  # human
            x = 910

        y = 300  # Middle of combat area

        unit = BattleUnit(unit_type, team, x, y)
        self.units.append(unit)
        return unit

    def update(self):
        """
        Update combat state for one frame.

        Returns:
            dict: Combat results {'undead_reached': bool, 'humans_reached': bool,
                   'undead_alive': int, 'humans_alive': int}
        """
        if not self.combat_active:
            return None

        results = {
            'undead_reached': False,
            'humans_reached': False,
            'undead_alive': 0,
            'humans_alive': 0,
            'undead_victorious': False,
            'humans_victorious': False
        }

        # Remove dead units
        self.units = [u for u in self.units if u.alive]

        # Count alive units
        for unit in self.units:
            if unit.team == 'undead':
                results['undead_alive'] += 1
            else:
                results['humans_alive'] += 1

        # Move units and check collisions
        for unit in self.units:
            if not unit.alive:
                continue

            # Check for collision with enemy
            target = unit.check_collision(self.units)

            if target:
                # Combat!
                unit.attack(target)
                target.attack(unit)  # Counter-attack
            else:
                # No collision, keep moving
                unit.move(self.units)

        # Check win conditions
        # Undead reach right wall (x >= 960)
        for unit in self.units:
            if unit.team == 'undead' and unit.x >= 960:
                results['undead_reached'] = True
                results['undead_victorious'] = True

        # Humans reach left wall (x <= 0)
        for unit in self.units:
            if unit.team == 'human' and unit.x <= 0:
                results['humans_reached'] = True
                results['humans_victorious'] = True

        # Check if all units of one side are dead
        if results['undead_alive'] == 0 and results['humans_alive'] > 0:
            results['humans_victorious'] = True
        elif results['humans_alive'] == 0 and results['undead_alive'] > 0:
            results['undead_victorious'] = True

        return results

    def start_battle(self):
        """Start a new battle."""
        self.combat_active = True
        self.units = []

    def end_battle(self):
        """End the current battle."""
        self.combat_active = False
        self.units = []

    def get_units(self):
        """Get all active battle units."""
        return self.units
