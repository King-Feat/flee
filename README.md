# Flee!

**A turn-based escape game on a 10×10 grid.** Reach the exit in the bottom-right corner before the enemies wear down your health.

![Flee! gameplay](demo.gif)

## How it plays

- You start in the top-left corner with **3 health**.
- Each turn you move **one tile**, then end your turn and the enemies move.
- Enemies chase you **25% of the time** and wander randomly otherwise, so every run plays out differently.
- Getting caught costs 1 health and knocks you back one tile. Lose all 3 and the game is over.
- A turn counter and an on-screen message box track how the run is going.

## Controls

| Input | Action |
| --- | --- |
| **Left-click an adjacent tile** | Move one tile (up, down, left or right) |
| **Enter** | End your turn |
| **U** | Undo your move this turn |
| **K** | Debug: take 1 damage, to test the health and lose states |

> **Note:** The **End Turn** and **Undo** buttons drawn at the bottom of the screen are not clickable. Clicking them was cut during development; use **Enter** and **U** instead, which work.

## Requirements

- **Python 3.10 or newer**
- **pygame-ce** (or classic `pygame` on Python 3.13 and older)

```
py -m pip install pygame-ce
```

## Run it

```
cd Flee!
py main.py
```

## What I built

I wrote the grid movement, the enemy behavior, the health and knockback system, the turn counter and the undo feature in Python with Pygame.
