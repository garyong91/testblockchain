# Snake Game

A classic terminal-based Snake game written in Python using the curses library.

## Description

Control a growing snake as it moves around the screen, eating food to grow longer. Avoid crashing into walls or your own body!

## Features

- Classic snake gameplay
- Score tracking
- Terminal-based graphics using Unicode characters
- Smooth controls
- Game over detection
- Restart functionality

## Requirements

- Python 3.x
- curses library (included with Python on Linux/Mac, requires windows-curses on Windows)

## Installation

### Linux/Mac
No additional installation needed - curses comes with Python.

### Windows
Install windows-curses:
```bash
pip install windows-curses
```

## How to Play

1. Run the game:
```bash
python3 snake_game.py
```

2. Controls:
   - **Arrow Keys**: Move the snake (Up, Down, Left, Right)
   - **Q**: Quit the game
   - **R**: Restart the game

3. Gameplay:
   - Guide the snake (●○○○) to eat the food (★)
   - Each food item increases your score by 10 points
   - The snake grows longer with each food eaten
   - Don't crash into walls or yourself!

## Game Rules

- The snake dies if it hits a wall
- The snake dies if it runs into itself
- Try to get the highest score possible!

## Tips

- Plan your moves ahead
- Leave yourself escape routes
- Don't corner yourself
- As the snake grows, the game gets harder!

## License

Free to use and modify.

## Author

Created with Claude Code

Enjoy the game!
