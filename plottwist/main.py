"""Main game loop and phase manager for Undead Army Builder."""

import pygame
import sys
from units import CombatSystem, UNITS
from research import ResearchSystem
from commander import Commander
from gui import GameGUI, SCREEN_WIDTH, SCREEN_HEIGHT


# Game phases
PHASES = ["GATHER", "MANAGE", "DEPLOY"]


class Game:
    """Main game class managing all systems."""

    def __init__(self):
        """Initialize the game."""
        # Initialize Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Undead Army Builder - MVP")
        self.clock = pygame.time.Clock()
        self.running = True

        # Game state
        self.current_phase_index = 0
        self.current_phase = PHASES[self.current_phase_index]

        # Player state
        self.player = {
            "form": "ghost",
            "hp": 100,
            "max_hp": 100,
            "resources": {"bones": 50, "souls": 10, "essence": 5},
            "undead_army": {},
            "research_unlocked": ["skeleton", "ghost"],
            "mythics_unlocked": []
        }

        # Game systems
        self.combat_system = CombatSystem()
        self.research_system = ResearchSystem()
        self.commander = Commander()
        self.gui = GameGUI(self.screen)

        # Battle state
        self.battle_active = False
        self.battle_result = None
        self.human_wave = {}

        print(f"Game initialized!")
        print(f"Commander: {self.commander}")
        print(f"Starting phase: {self.current_phase}")

    def handle_events(self):
        """Handle pygame events."""
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_clicked = True

        # Handle button clicks
        if mouse_clicked:
            self.handle_clicks(mouse_pos)

        return mouse_pos

    def handle_clicks(self, mouse_pos):
        """Handle mouse clicks on buttons."""
        # Check advance phase button
        if 'advance_phase' in self.gui.buttons:
            btn = self.gui.buttons['advance_phase']
            if btn.is_clicked(mouse_pos, True):
                self.advance_phase()

        # Check action buttons
        if 'actions' in self.gui.buttons:
            for action_id, action_data in self.gui.buttons['actions'].items():
                if isinstance(action_data, dict) and 'rect' in action_data:
                    # Custom button format (deploy/unlock)
                    if action_data['rect'].collidepoint(mouse_pos) and action_data.get('enabled', True):
                        self.handle_action(action_id, action_data)
                else:
                    # Button object
                    if action_data.is_clicked(mouse_pos, True):
                        self.handle_action(action_id, action_data)

        # Check research tree branch clicks
        if 'branches' in self.gui.buttons:
            for branch_name, branch_rect in self.gui.buttons['branches'].items():
                if branch_rect.collidepoint(mouse_pos):
                    self.gui.selected_branch = branch_name
                    print(f"Selected branch: {branch_name}")

    def handle_action(self, action_id, action_data):
        """Handle action button clicks."""
        print(f"Action: {action_id}")

        # GATHER phase actions
        if action_id == 'collect_bones':
            self.player['resources']['bones'] += 10
            print(f"Collected 10 bones. Total: {self.player['resources']['bones']}")

        elif action_id == 'collect_souls':
            self.player['resources']['souls'] += 5
            print(f"Collected 5 souls. Total: {self.player['resources']['souls']}")

        elif action_id == 'collect_essence':
            self.player['resources']['essence'] += 2
            print(f"Collected 2 essence. Total: {self.player['resources']['essence']}")

        # MANAGE phase actions - crafting
        elif action_id.startswith('craft_'):
            unit_type = action_id.replace('craft_', '')
            self.craft_unit(unit_type)

        # MANAGE phase actions - unlocking
        elif action_id.startswith('unlock_'):
            unit_type = action_data.get('unit_type')
            if unit_type:
                success = self.research_system.unlock_unit(unit_type, self.player['resources'])
                if success:
                    print(f"Successfully unlocked {unit_type}!")
                else:
                    print(f"Failed to unlock {unit_type}")

        # DEPLOY phase actions
        elif action_id.startswith('deploy_'):
            unit_type = action_data.get('unit_type')
            count = action_data.get('count', 1)
            if unit_type:
                self.deploy_units(unit_type, count)

    def craft_unit(self, unit_type):
        """Craft a unit and add to army."""
        # Check if unlocked
        if not self.research_system.is_unlocked(unit_type):
            print(f"Cannot craft {unit_type}: not unlocked")
            return False

        # Get unit cost
        unit_data = UNITS[unit_type]
        cost = unit_data['cost']

        # Check if can afford
        can_afford = all(
            self.player['resources'].get(resource, 0) >= amount
            for resource, amount in cost.items()
        )

        if not can_afford:
            print(f"Cannot craft {unit_type}: not enough resources")
            return False

        # Deduct resources
        for resource, amount in cost.items():
            self.player['resources'][resource] -= amount

        # Add to army
        if unit_type not in self.player['undead_army']:
            self.player['undead_army'][unit_type] = 0

        self.player['undead_army'][unit_type] += 1

        print(f"Crafted 1 {unit_type}! Army count: {self.player['undead_army'][unit_type]}")
        return True

    def deploy_units(self, unit_type, count):
        """Deploy units to battle."""
        # Check if have enough units
        available = self.player['undead_army'].get(unit_type, 0)
        actual_count = min(count, available)

        if actual_count <= 0:
            print(f"No {unit_type} available to deploy")
            return

        # Start battle if not already started
        if not self.battle_active:
            self.start_battle()

        # Spawn units
        for _ in range(actual_count):
            self.combat_system.spawn_unit(unit_type, 'undead')

        # Remove from army
        self.player['undead_army'][unit_type] -= actual_count

        print(f"Deployed {actual_count} {unit_type} to battle!")

    def start_battle(self):
        """Start a new battle."""
        print("=== BATTLE START ===")
        self.battle_active = True
        self.battle_result = None

        # Calculate threat and spawn human wave
        self.commander.calculate_threat(self.player['undead_army'], self.player['resources'])
        self.human_wave = self.commander.spawn_wave()

        print(f"Commander {self.commander.name} spawns: {self.human_wave}")
        print(f"Threat level: {self.commander.threat_score}/10")

        # Spawn human units
        for unit_type, count in self.human_wave.items():
            for _ in range(count):
                self.combat_system.spawn_unit(unit_type, 'human')

        self.combat_system.start_battle()

    def update_battle(self):
        """Update battle state."""
        if not self.battle_active:
            return

        # Update combat
        results = self.combat_system.update()

        if results:
            # Check for battle end conditions
            if results['undead_victorious']:
                self.end_battle(True)
            elif results['humans_victorious']:
                self.end_battle(False)

    def end_battle(self, player_won):
        """End the current battle."""
        print("=== BATTLE END ===")

        if player_won:
            print("VICTORY! Undead forces triumph!")
            # Award resources
            reward_bones = 20
            reward_souls = 10
            self.player['resources']['bones'] += reward_bones
            self.player['resources']['souls'] += reward_souls
            print(f"Rewards: +{reward_bones} bones, +{reward_souls} souls")

            # Record result
            self.commander.record_battle_result(True)

        else:
            print("DEFEAT! The humans have won...")
            # Player takes damage
            damage = 10
            self.player['hp'] -= damage
            print(f"You took {damage} damage. HP: {self.player['hp']}/{self.player['max_hp']}")

            # Record result
            self.commander.record_battle_result(False)

            # Check game over
            if self.player['hp'] <= 0:
                print("GAME OVER - You have been defeated!")
                self.running = False

        self.battle_active = False
        self.combat_system.end_battle()

    def advance_phase(self):
        """Advance to the next phase."""
        # Can't advance during active battle
        if self.battle_active:
            print("Cannot advance phase during battle!")
            return

        # Move to next phase
        self.current_phase_index = (self.current_phase_index + 1) % len(PHASES)
        self.current_phase = PHASES[self.current_phase_index]

        print(f"=== Phase changed to {self.current_phase} ===")

        # Phase-specific initialization
        if self.current_phase == "DEPLOY":
            # Reset battle state
            self.battle_result = None

    def update(self):
        """Update game state."""
        # Update battle if active
        if self.current_phase == "DEPLOY":
            self.update_battle()

    def render(self):
        """Render all game elements."""
        # Clear screen
        self.screen.fill((0, 0, 0))

        # Draw all panels
        self.gui.draw_player_card(self.player)
        self.gui.draw_research_tree(self.research_system)
        self.gui.draw_combat_view(self.combat_system, self.current_phase)
        self.gui.draw_actions_panel(self.current_phase, self.player, self.research_system)

        # Draw phase indicator
        self.gui.draw_phase_indicator(self.current_phase, PHASES)

        # Draw advance phase button
        mouse_pos = pygame.mouse.get_pos()
        advance_btn = self.gui.draw_advance_phase_button()
        advance_btn.check_hover(mouse_pos)
        advance_btn.enabled = not self.battle_active
        advance_btn.draw(self.screen, self.gui.font)

        # Draw commander info if in DEPLOY phase
        if self.current_phase == "DEPLOY":
            self.gui.draw_commander_info(self.commander)

        # Update display
        pygame.display.flip()

    def run(self):
        """Main game loop."""
        while self.running:
            # Handle events
            self.handle_events()

            # Update game state
            self.update()

            # Render
            self.render()

            # Cap framerate
            self.clock.tick(60)

        # Cleanup
        pygame.quit()
        sys.exit()


def main():
    """Entry point."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
