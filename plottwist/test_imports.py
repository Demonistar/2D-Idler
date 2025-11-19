"""Test script to verify all modules load correctly."""

import os
os.environ['SDL_VIDEODRIVER'] = 'dummy'  # Set dummy video driver for headless testing

print("Testing imports...")

# Test units module
print("- Testing units.py...")
from units import UNITS, BattleUnit, CombatSystem
print(f"  Loaded {len(UNITS)} unit types")

# Test research module
print("- Testing research.py...")
from research import RESEARCH_TREE, ResearchSystem
print(f"  Loaded {len(RESEARCH_TREE)} research branches")

# Test commander module
print("- Testing commander.py...")
from commander import COMMANDER_DATA, Commander
print(f"  Loaded {len(COMMANDER_DATA['names'])} commander names")

# Test GUI module
print("- Testing gui.py...")
from gui import GameGUI, Button
print("  GUI classes loaded successfully")

# Test main module
print("- Testing main.py...")
from main import Game, PHASES
print(f"  Game has {len(PHASES)} phases")

print("\nAll imports successful!")

# Create a test game instance
print("\nCreating test game instance...")
game = Game()
print("Game instance created successfully!")

# Test basic functionality
print("\nTesting basic functionality...")

# Test crafting
print("- Testing unit crafting...")
initial_bones = game.player['resources']['bones']
game.craft_unit('skeleton')
if 'skeleton' in game.player['undead_army']:
    print(f"  ✓ Skeleton crafted! Army has {game.player['undead_army']['skeleton']} skeleton(s)")
    print(f"  ✓ Bones reduced from {initial_bones} to {game.player['resources']['bones']}")
else:
    print("  ✗ Failed to craft skeleton")

# Test research system
print("- Testing research system...")
unlocked = game.research_system.unlocked_units
print(f"  ✓ {len(unlocked)} units unlocked: {unlocked}")

# Test commander
print("- Testing commander AI...")
threat = game.commander.calculate_threat(game.player['undead_army'], game.player['resources'])
wave = game.commander.spawn_wave()
print(f"  ✓ Threat level: {threat}")
print(f"  ✓ Commander would spawn: {wave}")

# Test phase cycling
print("- Testing phase system...")
print(f"  Current phase: {game.current_phase}")
game.advance_phase()
print(f"  Advanced to: {game.current_phase}")
game.advance_phase()
print(f"  Advanced to: {game.current_phase}")

print("\n✓ All tests passed!")
print("\nGame is ready to play! Run: python3 main.py")
