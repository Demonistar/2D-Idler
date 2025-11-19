# Quick Start Guide

## Installation

```bash
cd plottwist
pip install -r requirements.txt
```

## Run the Game

```bash
python main.py
```

## MVP Features Implemented ✓

### Core Systems
- [x] **Phase-based gameplay** - 3 phases: GATHER → MANAGE → DEPLOY
- [x] **Resource management** - Bones, Souls, Essence
- [x] **Unit crafting** - Spend resources to build your army
- [x] **Combat system** - Side-scrolling battles with collision detection
- [x] **Research tree** - 5 branches with 12+ unit types
- [x] **Commander AI** - Adaptive difficulty based on threat level

### GUI (1280x720)
- [x] **Player Card** (top left) - Shows form, HP, resources
- [x] **Research Tree** (bottom left) - 5 colored branch circles, clickable
- [x] **Combat View** (top right) - Battle visualization with moving units
- [x] **Actions Panel** (bottom right) - Phase-specific buttons

### Gameplay Loop

**GATHER Phase:**
- Click buttons to collect resources
- Bones +10, Souls +5, Essence +2

**MANAGE Phase:**
- Craft units using collected resources
- Unlock new units from research tree
- Build your army composition

**DEPLOY Phase:**
- Deploy units (1, 5, or All at a time)
- Watch real-time combat
- Victory = resources, Defeat = HP loss

## Test Results

```
✓ Phase cycling works
✓ Resource collection works
✓ Unit crafting works
✓ Unit deployment works
✓ Combat system works (movement, collision, damage)
✓ Commander AI scales difficulty
✓ Research tree unlocking works
```

## Controls

- **Mouse**: Click all buttons
- **Next Phase**: Bottom right corner
- **Research Branches**: Click colored circles to view units

## Starting State

- Form: Ghost
- HP: 100/100
- Resources: 50 bones, 10 souls, 5 essence
- Unlocked units: Skeleton, Ghost
- Commander: Random name + 2 personalities

## Tips

1. Gather resources before advancing to MANAGE
2. Build a balanced army - mix fast and strong units
3. Watch the commander's threat level - it affects enemy strength
4. Victory gives resources; use them to unlock advanced units
5. Don't let your HP reach 0!

## Development Time

- Core systems: ~30 min
- GUI implementation: ~30 min
- Combat system: ~25 min
- Testing & polish: ~15 min
- **Total: ~1.5 hours** (MVP goal achieved!)
