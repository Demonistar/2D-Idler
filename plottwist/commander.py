"""Commander AI with personality and threat calculation for Undead Army Builder."""

import json
import os
import random


# Load commander data from JSON
def load_commander_data():
    """Load commander names and personalities from data/commanders.json."""
    json_path = os.path.join(os.path.dirname(__file__), 'data', 'commanders.json')
    with open(json_path, 'r') as f:
        return json.load(f)


COMMANDER_DATA = load_commander_data()


class Commander:
    """AI commander that reacts to player actions."""

    def __init__(self):
        """Initialize a new commander with random name and personality."""
        self.name = random.choice(COMMANDER_DATA['names'])
        # Pick 2 random personalities
        self.personalities = random.sample(COMMANDER_DATA['personalities'], 2)
        self.threat_score = 0
        self.memory = []  # Store past events
        self.battles_fought = 0
        self.battles_won = 0
        self.battles_lost = 0

    def calculate_threat(self, player_army, player_resources):
        """
        Calculate threat score based on player's army and resources.

        Args:
            player_army: Dict of {unit_type: count}
            player_resources: Dict of resources

        Returns:
            int: Current threat score (0-10)
        """
        threat = 0

        # Count total units
        total_units = sum(player_army.values())
        threat += min(total_units // 5, 3)  # +1 per 5 units, max +3

        # Check for advanced units
        advanced_units = ['ghoul', 'specter', 'shadow', 'wight', 'lich', 'golem']
        for unit_type in advanced_units:
            if player_army.get(unit_type, 0) > 0:
                threat += 1

        # Check resources
        total_resources = sum(player_resources.values())
        threat += min(total_resources // 50, 2)  # +1 per 50 resources, max +2

        # Add battles lost
        threat += min(self.battles_lost, 3)

        # Cap at 10
        self.threat_score = min(threat, 10)
        return self.threat_score

    def spawn_wave(self, threat_score=None):
        """
        Generate a wave of human units based on threat score.

        Args:
            threat_score: Optional override for threat score

        Returns:
            dict: {unit_type: count} for units to spawn
        """
        if threat_score is None:
            threat_score = self.threat_score

        wave = {}

        # Personality modifiers
        is_aggressive = 'aggressive' in self.personalities
        is_cautious = 'cautious' in self.personalities
        is_strategist = 'strategist' in self.personalities

        # Base wave composition
        if threat_score < 3:
            # Early game - mostly peasants
            wave['peasant'] = 10 if is_aggressive else 5
        elif threat_score < 7:
            # Mid game - mix of peasants and guards
            wave['peasant'] = 5 if not is_cautious else 8
            wave['guard'] = 3 if not is_cautious else 5
        else:
            # Late game - guards and knights
            wave['guard'] = 5
            wave['knight'] = 2 if not is_cautious else 3

        # Strategist adds more variety
        if is_strategist and threat_score >= 5:
            wave['knight'] = wave.get('knight', 0) + 1

        # Aggressive commanders add 50% more units
        if is_aggressive:
            for unit_type in wave:
                wave[unit_type] = int(wave[unit_type] * 1.5)

        self.battles_fought += 1
        return wave

    def record_battle_result(self, player_won):
        """
        Record the result of a battle.

        Args:
            player_won: True if player won, False if commander won
        """
        if player_won:
            self.battles_lost += 1
            self.memory.append(f"Battle {self.battles_fought}: Defeated")
        else:
            self.battles_won += 1
            self.memory.append(f"Battle {self.battles_fought}: Victory")

        # Limit memory to last 10 battles
        if len(self.memory) > 10:
            self.memory.pop(0)

    def get_status_message(self):
        """Get a status message based on personality and threat score."""
        messages = []

        # Threat-based messages
        if self.threat_score < 3:
            messages.extend([
                "The undead menace is weak. We shall crush them easily.",
                "A minor threat. Send the militia.",
                "This won't take long."
            ])
        elif self.threat_score < 7:
            messages.extend([
                "The dead grow stronger. We need more soldiers.",
                "This is becoming concerning. Prepare the guards.",
                "They're getting organized. We must respond in kind."
            ])
        else:
            messages.extend([
                "This is a dire threat! Deploy the knights!",
                "The undead horde is overwhelming. We need our best fighters.",
                "By the gods... what have they become?"
            ])

        # Personality-based messages
        if 'aggressive' in self.personalities:
            messages.extend([
                "Attack! No mercy for the undead!",
                "We'll take the fight to them!",
                "Offense is the best defense!"
            ])
        elif 'cautious' in self.personalities:
            messages.extend([
                "Hold the line. Don't overextend.",
                "We must be careful. The dead are cunning.",
                "Defense first, then we strike."
            ])

        if 'strategist' in self.personalities:
            messages.extend([
                "I have a plan. Trust in the strategy.",
                "Every move is calculated.",
                "We'll outthink these mindless corpses."
            ])

        return random.choice(messages) if messages else "Prepare for battle."

    def __str__(self):
        """String representation of commander."""
        return f"{self.name} ({', '.join(self.personalities)})"
