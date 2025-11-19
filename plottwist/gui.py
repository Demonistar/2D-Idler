"""Pygame GUI rendering and UI panels for Undead Army Builder."""

import pygame
from units import UNITS


# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (192, 192, 192)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Screen dimensions
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# Panel dimensions
PLAYER_CARD_WIDTH = 320
PLAYER_CARD_HEIGHT = 360
RESEARCH_TREE_WIDTH = 320
RESEARCH_TREE_HEIGHT = 360
COMBAT_VIEW_WIDTH = 960
COMBAT_VIEW_HEIGHT = 360
ACTIONS_PANEL_WIDTH = 960
ACTIONS_PANEL_HEIGHT = 360


class Button:
    """Simple button class."""

    def __init__(self, x, y, width, height, text, color=GRAY, text_color=WHITE):
        """Initialize a button."""
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hovered = False
        self.enabled = True

    def draw(self, screen, font):
        """Draw the button."""
        # Determine color based on state
        if not self.enabled:
            color = DARK_GRAY
        elif self.hovered:
            color = LIGHT_GRAY
        else:
            color = self.color

        # Draw button rectangle
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)  # Border

        # Draw text
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def check_hover(self, mouse_pos):
        """Check if mouse is hovering over button."""
        self.hovered = self.rect.collidepoint(mouse_pos)
        return self.hovered

    def is_clicked(self, mouse_pos, mouse_clicked):
        """Check if button was clicked."""
        return self.enabled and self.hovered and mouse_clicked


class GameGUI:
    """Main GUI class for rendering all panels."""

    def __init__(self, screen):
        """Initialize the GUI."""
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 32)
        self.small_font = pygame.font.Font(None, 20)

        # Buttons
        self.buttons = {}
        self.selected_branch = None

    def draw_player_card(self, player_state):
        """
        Draw the player card panel.

        Args:
            player_state: Dict with player info (form, hp, resources)
        """
        # Panel background
        panel_rect = pygame.Rect(0, 0, PLAYER_CARD_WIDTH, PLAYER_CARD_HEIGHT)
        pygame.draw.rect(self.screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(self.screen, WHITE, panel_rect, 2)

        # Title
        title = self.title_font.render("Player", True, WHITE)
        self.screen.blit(title, (10, 10))

        # Form placeholder (colored rectangle)
        form_color = {
            'ghost': (150, 150, 220),
            'skeleton': (200, 200, 200),
            'zombie': (100, 150, 100)
        }.get(player_state['form'], WHITE)

        form_rect = pygame.Rect(85, 50, 150, 150)
        pygame.draw.rect(self.screen, form_color, form_rect)
        pygame.draw.rect(self.screen, WHITE, form_rect, 2)

        # Form label
        form_text = self.font.render(player_state['form'].upper(), True, WHITE)
        form_text_rect = form_text.get_rect(center=(160, 225))
        self.screen.blit(form_text, form_text_rect)

        # HP bar
        hp_label = self.font.render("HP:", True, WHITE)
        self.screen.blit(hp_label, (10, 250))

        hp_bar_rect = pygame.Rect(60, 250, 240, 30)
        pygame.draw.rect(self.screen, DARK_GRAY, hp_bar_rect)

        hp_percentage = player_state['hp'] / player_state.get('max_hp', 100)
        hp_fill_width = int(240 * hp_percentage)
        hp_fill_rect = pygame.Rect(60, 250, hp_fill_width, 30)
        pygame.draw.rect(self.screen, GREEN if hp_percentage > 0.3 else RED, hp_fill_rect)

        pygame.draw.rect(self.screen, WHITE, hp_bar_rect, 2)

        # HP text
        hp_text = self.font.render(f"{player_state['hp']}/{player_state.get('max_hp', 100)}", True, WHITE)
        hp_text_rect = hp_text.get_rect(center=(180, 265))
        self.screen.blit(hp_text, hp_text_rect)

        # Resources
        resources_y = 300
        resources_label = self.font.render("Resources:", True, WHITE)
        self.screen.blit(resources_label, (10, resources_y))

        resources_y += 30
        for resource, amount in player_state['resources'].items():
            res_text = self.small_font.render(f"{resource.capitalize()}: {amount}", True, WHITE)
            self.screen.blit(res_text, (20, resources_y))
            resources_y += 25

    def draw_research_tree(self, research_system):
        """
        Draw the research tree panel.

        Args:
            research_system: ResearchSystem instance
        """
        # Panel background
        panel_rect = pygame.Rect(0, PLAYER_CARD_HEIGHT, RESEARCH_TREE_WIDTH, RESEARCH_TREE_HEIGHT)
        pygame.draw.rect(self.screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(self.screen, WHITE, panel_rect, 2)

        # Title
        title = self.title_font.render("Research", True, WHITE)
        self.screen.blit(title, (10, PLAYER_CARD_HEIGHT + 10))

        # Draw branch circles
        branches = research_system.get_all_branches()
        circle_y = PLAYER_CARD_HEIGHT + 60
        circle_x_start = 60
        circle_spacing = 50

        self.buttons['branches'] = {}

        for i, branch in enumerate(branches):
            # Position circles in a grid
            row = i // 3
            col = i % 3
            x = circle_x_start + col * 90
            y = circle_y + row * 90

            # Get branch color
            color = research_system.get_branch_color(branch)

            # Draw circle
            pygame.draw.circle(self.screen, color, (x, y), 30)
            pygame.draw.circle(self.screen, WHITE, (x, y), 30, 2)

            # Highlight if selected
            if self.selected_branch == branch:
                pygame.draw.circle(self.screen, YELLOW, (x, y), 35, 3)

            # Store button area for clicking
            self.buttons['branches'][branch] = pygame.Rect(x - 30, y - 30, 60, 60)

            # Branch name
            branch_name = research_system.get_branch_name(branch)
            name_text = self.small_font.render(branch_name[:8], True, WHITE)
            name_rect = name_text.get_rect(center=(x, y + 45))
            self.screen.blit(name_text, name_rect)

        # If branch selected, show units
        if self.selected_branch:
            units_y = PLAYER_CARD_HEIGHT + 240
            units_label = self.small_font.render(f"{research_system.get_branch_name(self.selected_branch)} Units:", True, WHITE)
            self.screen.blit(units_label, (10, units_y))

            units_y += 25
            branch_units = research_system.get_branch_units(self.selected_branch)
            for unit_type in branch_units:
                is_unlocked = research_system.is_unlocked(unit_type)
                color = GREEN if is_unlocked else RED

                unit_text = self.small_font.render(
                    f"{'✓' if is_unlocked else '✗'} {unit_type}",
                    True,
                    color
                )
                self.screen.blit(unit_text, (20, units_y))
                units_y += 20

    def draw_combat_view(self, combat_system, current_phase):
        """
        Draw the combat/town view panel.

        Args:
            combat_system: CombatSystem instance
            current_phase: Current game phase
        """
        # Panel background
        panel_rect = pygame.Rect(PLAYER_CARD_WIDTH, 0, COMBAT_VIEW_WIDTH, COMBAT_VIEW_HEIGHT)
        pygame.draw.rect(self.screen, BLACK, panel_rect)
        pygame.draw.rect(self.screen, WHITE, panel_rect, 2)

        # Offset for drawing in panel
        offset_x = PLAYER_CARD_WIDTH
        offset_y = 0

        if current_phase == "DEPLOY":
            # Draw walls
            # Left wall (undead base)
            left_wall = pygame.Rect(offset_x, offset_y, 10, COMBAT_VIEW_HEIGHT)
            pygame.draw.rect(self.screen, BLUE, left_wall)

            # Right wall (human fort)
            right_wall = pygame.Rect(offset_x + COMBAT_VIEW_WIDTH - 10, offset_y, 10, COMBAT_VIEW_HEIGHT)
            pygame.draw.rect(self.screen, RED, right_wall)

            # Draw ground line
            ground_y = offset_y + COMBAT_VIEW_HEIGHT - 60
            pygame.draw.line(self.screen, GRAY, (offset_x, ground_y), (offset_x + COMBAT_VIEW_WIDTH, ground_y), 2)

            # Draw units
            units = combat_system.get_units()
            for unit in units:
                if not unit.alive:
                    continue

                # Unit position (relative to panel)
                unit_x = offset_x + unit.x
                unit_y = ground_y - 30  # Place units on ground

                # Draw unit as rectangle
                unit_rect = pygame.Rect(unit_x - 10, unit_y - 20, 20, 40)
                pygame.draw.rect(self.screen, unit.get_color(), unit_rect)
                pygame.draw.rect(self.screen, WHITE, unit_rect, 1)

                # Draw HP bar above unit
                hp_percentage = unit.hp / unit.max_hp
                hp_bar_width = 20
                hp_bar_height = 4
                hp_bar_rect = pygame.Rect(unit_x - 10, unit_y - 25, hp_bar_width, hp_bar_height)
                pygame.draw.rect(self.screen, RED, hp_bar_rect)

                hp_fill_rect = pygame.Rect(unit_x - 10, unit_y - 25, int(hp_bar_width * hp_percentage), hp_bar_height)
                pygame.draw.rect(self.screen, GREEN, hp_fill_rect)

        else:
            # GATHER or MANAGE phase - show placeholder town
            town_text = self.title_font.render(f"{current_phase} Phase", True, WHITE)
            town_rect = town_text.get_rect(center=(offset_x + COMBAT_VIEW_WIDTH // 2, offset_y + COMBAT_VIEW_HEIGHT // 2))
            self.screen.blit(town_text, town_rect)

    def draw_actions_panel(self, current_phase, player_state, research_system):
        """
        Draw the actions panel (bottom right).

        Args:
            current_phase: Current game phase
            player_state: Player state dict
            research_system: ResearchSystem instance
        """
        # Panel background
        panel_rect = pygame.Rect(PLAYER_CARD_WIDTH, COMBAT_VIEW_HEIGHT, ACTIONS_PANEL_WIDTH, ACTIONS_PANEL_HEIGHT)
        pygame.draw.rect(self.screen, DARK_GRAY, panel_rect)
        pygame.draw.rect(self.screen, WHITE, panel_rect, 2)

        offset_x = PLAYER_CARD_WIDTH
        offset_y = COMBAT_VIEW_HEIGHT

        # Title
        title = self.title_font.render(f"Actions - {current_phase}", True, WHITE)
        self.screen.blit(title, (offset_x + 10, offset_y + 10))

        # Clear action buttons for this frame
        if 'actions' not in self.buttons:
            self.buttons['actions'] = {}

        self.buttons['actions'].clear()

        if current_phase == "GATHER":
            # Resource collection buttons
            button_y = offset_y + 60
            button_spacing = 60

            # Collect bones button
            bones_btn = Button(offset_x + 20, button_y, 200, 50, "Collect Bones (+10)", GREEN)
            self.buttons['actions']['collect_bones'] = bones_btn

            # Collect souls button
            souls_btn = Button(offset_x + 240, button_y, 200, 50, "Collect Souls (+5)", BLUE)
            self.buttons['actions']['collect_souls'] = souls_btn

            # Collect essence button
            essence_btn = Button(offset_x + 460, button_y, 200, 50, "Collect Essence (+2)", (200, 0, 200))
            self.buttons['actions']['collect_essence'] = essence_btn

        elif current_phase == "MANAGE":
            # Unit crafting buttons
            button_y = offset_y + 60
            button_x = offset_x + 20
            button_width = 180
            button_height = 45
            buttons_per_row = 5
            button_spacing = 10

            unlocked_units = [u for u in research_system.unlocked_units if u not in ['peasant', 'guard', 'knight']]

            for i, unit_type in enumerate(unlocked_units):
                row = i // buttons_per_row
                col = i % buttons_per_row

                x = button_x + col * (button_width + button_spacing)
                y = button_y + row * (button_height + button_spacing)

                # Get unit cost
                unit_data = UNITS[unit_type]
                cost = unit_data['cost']

                # Check if can afford
                can_afford = all(
                    player_state['resources'].get(resource, 0) >= amount
                    for resource, amount in cost.items()
                )

                # Create button
                color = GREEN if can_afford else RED
                cost_str = ", ".join([f"{v}{k[0].upper()}" for k, v in cost.items()])
                btn_text = f"Craft {unit_type}\n({cost_str})"

                btn = Button(x, y, button_width, button_height, unit_type, color)
                btn.enabled = can_afford
                self.buttons['actions'][f'craft_{unit_type}'] = btn

                # Draw button manually with multi-line text
                btn_color = color if can_afford else DARK_GRAY
                btn_rect = pygame.Rect(x, y, button_width, button_height)
                pygame.draw.rect(self.screen, btn_color, btn_rect)
                pygame.draw.rect(self.screen, WHITE, btn_rect, 2)

                # Draw text
                name_text = self.small_font.render(unit_type, True, WHITE)
                name_rect = name_text.get_rect(center=(x + button_width // 2, y + 15))
                self.screen.blit(name_text, name_rect)

                cost_text = self.small_font.render(f"({cost_str})", True, WHITE)
                cost_rect = cost_text.get_rect(center=(x + button_width // 2, y + 32))
                self.screen.blit(cost_text, cost_rect)

            # Research/unlock section
            unlock_y = offset_y + 200
            unlock_label = self.font.render("Unlock New Units:", True, WHITE)
            self.screen.blit(unlock_label, (offset_x + 20, unlock_y))

            unlock_y += 35
            locked_units = research_system.get_locked_units()[:5]  # Show first 5

            for i, unit_type in enumerate(locked_units):
                unit_data = UNITS[unit_type]
                cost = unit_data['cost']

                can_afford = all(
                    player_state['resources'].get(resource, 0) >= amount
                    for resource, amount in cost.items()
                )

                color = GREEN if can_afford else RED
                cost_str = ", ".join([f"{v} {k}" for k, v in cost.items()])

                unlock_text = self.small_font.render(
                    f"Unlock {unit_type} ({cost_str})",
                    True,
                    color
                )
                self.screen.blit(unlock_text, (offset_x + 30, unlock_y))

                # Add unlock button
                unlock_btn_rect = pygame.Rect(offset_x + 400, unlock_y - 5, 100, 25)
                self.buttons['actions'][f'unlock_{unit_type}'] = {
                    'rect': unlock_btn_rect,
                    'enabled': can_afford,
                    'unit_type': unit_type
                }

                btn_color = GREEN if can_afford else DARK_GRAY
                pygame.draw.rect(self.screen, btn_color, unlock_btn_rect)
                pygame.draw.rect(self.screen, WHITE, unlock_btn_rect, 2)

                unlock_btn_text = self.small_font.render("Unlock", True, WHITE)
                unlock_btn_rect_center = unlock_btn_text.get_rect(center=unlock_btn_rect.center)
                self.screen.blit(unlock_btn_text, unlock_btn_rect_center)

                unlock_y += 30

        elif current_phase == "DEPLOY":
            # Unit deployment interface
            deploy_y = offset_y + 60

            # Show army composition
            army_label = self.font.render("Your Army:", True, WHITE)
            self.screen.blit(army_label, (offset_x + 20, deploy_y))

            deploy_y += 35

            # Display each unit type in army
            for unit_type, count in player_state.get('undead_army', {}).items():
                if count <= 0:
                    continue

                unit_text = self.small_font.render(f"{unit_type}: {count}", True, WHITE)
                self.screen.blit(unit_text, (offset_x + 30, deploy_y))

                # Deploy buttons
                btn_x = offset_x + 250

                # Deploy 1
                deploy_1_btn = pygame.Rect(btn_x, deploy_y - 5, 60, 25)
                self.buttons['actions'][f'deploy_1_{unit_type}'] = {
                    'rect': deploy_1_btn,
                    'count': 1,
                    'unit_type': unit_type,
                    'enabled': count >= 1
                }
                pygame.draw.rect(self.screen, GREEN if count >= 1 else DARK_GRAY, deploy_1_btn)
                pygame.draw.rect(self.screen, WHITE, deploy_1_btn, 2)
                btn_text = self.small_font.render("1", True, WHITE)
                self.screen.blit(btn_text, (btn_x + 25, deploy_y))

                # Deploy 5
                btn_x += 70
                deploy_5_btn = pygame.Rect(btn_x, deploy_y - 5, 60, 25)
                self.buttons['actions'][f'deploy_5_{unit_type}'] = {
                    'rect': deploy_5_btn,
                    'count': 5,
                    'unit_type': unit_type,
                    'enabled': count >= 5
                }
                pygame.draw.rect(self.screen, GREEN if count >= 5 else DARK_GRAY, deploy_5_btn)
                pygame.draw.rect(self.screen, WHITE, deploy_5_btn, 2)
                btn_text = self.small_font.render("5", True, WHITE)
                self.screen.blit(btn_text, (btn_x + 25, deploy_y))

                # Deploy All
                btn_x += 70
                deploy_all_btn = pygame.Rect(btn_x, deploy_y - 5, 60, 25)
                self.buttons['actions'][f'deploy_all_{unit_type}'] = {
                    'rect': deploy_all_btn,
                    'count': count,
                    'unit_type': unit_type,
                    'enabled': count > 0
                }
                pygame.draw.rect(self.screen, GREEN if count > 0 else DARK_GRAY, deploy_all_btn)
                pygame.draw.rect(self.screen, WHITE, deploy_all_btn, 2)
                btn_text = self.small_font.render("All", True, WHITE)
                self.screen.blit(btn_text, (btn_x + 20, deploy_y))

                deploy_y += 35

    def draw_phase_indicator(self, current_phase, phases):
        """Draw the current phase indicator at top center."""
        phase_text = self.title_font.render(f"Phase: {current_phase}", True, YELLOW)
        phase_rect = phase_text.get_rect(center=(SCREEN_WIDTH // 2, 20))
        self.screen.blit(phase_text, phase_rect)

    def draw_advance_phase_button(self):
        """Draw the advance phase button."""
        if 'advance_phase' not in self.buttons:
            self.buttons['advance_phase'] = Button(
                SCREEN_WIDTH - 220,
                SCREEN_HEIGHT - 70,
                200,
                50,
                "Next Phase",
                YELLOW,
                BLACK
            )

        return self.buttons['advance_phase']

    def draw_commander_info(self, commander):
        """Draw commander information."""
        info_y = 50
        info_x = PLAYER_CARD_WIDTH + 20

        # Commander name
        name_text = self.font.render(f"Commander: {commander.name}", True, WHITE)
        self.screen.blit(name_text, (info_x, info_y))

        # Threat score
        threat_text = self.small_font.render(f"Threat: {commander.threat_score}/10", True, RED if commander.threat_score > 5 else YELLOW)
        self.screen.blit(threat_text, (info_x, info_y + 25))
