# Undead Army Builder - MVP

A 2D side-scrolling undead management idle game with phase-based gameplay.

## Features

- **Phase-based gameplay loop**: Gather → Manage → Deploy
- **Resource management**: Collect bones, souls, and essence
- **Unit crafting system**: Build your undead army with 12+ unit types
- **Research tree**: 5 branches (Corporeal, Intangible, Bestial, Cursed, Arcane)
- **Combat system**: Deploy units and battle human forces
- **Commander AI**: Adaptive enemy that responds to your strength

## Installation

1. Install Python 3.x
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Game

```bash
python main.py
```

## How to Play

### GATHER Phase
- Click resource collection buttons to gather bones, souls, and essence
- Resources are used to craft units and unlock research

### MANAGE Phase
- **Craft Units**: Click unit buttons to create undead minions
- **Unlock Research**: Spend resources to unlock new unit types from the research tree
- Click on colored circles in the Research panel to view branch units

### DEPLOY Phase
- Deploy your army using the 1/5/All buttons next to each unit type
- Watch the battle unfold as your undead forces clash with human defenders
- Victory rewards resources; defeat damages your HP

### Winning
- Reach the enemy fortress (right side) with your units
- Eliminate all enemy units

### Losing
- Enemy units reach your base (left side)
- Your HP drops to 0

## Game Controls

- **Mouse**: Click buttons to perform actions
- **Next Phase button**: Advance to the next phase (bottom right)

## Unit Types

### Starting Units
- **Skeleton**: Basic corporeal fighter (5 bones)
- **Ghost**: Fast intangible unit with fear aura (3 souls)

### Advanced Units
Unlock through the research tree by spending resources:
- **Corporeal Branch**: Zombie, Ghoul
- **Intangible Branch**: Specter, Shadow
- **Bestial Branch**: Gravehound, Bone Wolf
- **Cursed Branch**: Wight, Lich
- **Arcane Branch**: Bone Totem, Golem

## Commander AI

The enemy commander adapts to your threat level:
- **Low Threat (0-2)**: Sends peasant militia
- **Medium Threat (3-6)**: Deploys guards
- **High Threat (7-10)**: Unleashes knights

Commander personalities affect battle tactics:
- **Aggressive**: More units per wave
- **Cautious**: Stronger defensive focus
- **Strategist**: Better unit composition

## Development

### File Structure
```
plottwist/
├── main.py              # Game loop and phase manager
├── units.py             # Unit definitions and combat logic
├── gui.py               # Pygame rendering and UI
├── research.py          # Research tree and unlock system
├── commander.py         # AI personality and threat calculation
├── data/
│   ├── units.json       # Unit stats
│   ├── research.json    # Research tree structure
│   └── commanders.json  # Commander names and personalities
└── assets/              # (Future: sprite graphics)
```

## Testing Checklist

- [x] Can cycle through all 3 phases
- [x] Can craft units in MANAGE phase
- [x] Can deploy units in DEPLOY phase
- [x] Units move and collide
- [x] Commander spawns harder waves after victories
- [x] Can unlock new units from research tree

## Future Features (Post-MVP)

- Era progression system
- Hiding mode mechanics
- Mythic unit crafting
- Equipment system
- Save/load functionality
- Better graphics and animations
- Sound effects and music

## Credits

Created for the PlotTwist game jam - 1.5 hour MVP challenge!
