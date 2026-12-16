# EE103 Bonus Project - Zip Puzzle Game

## Project Description

This project is a Zip Puzzle game developed in Python using pygame for the EE103 Introduction to Programming course.

The objective is to connect numbered cells in the correct order while visiting every cell on the grid exactly once.

The game includes 10 levels with increasing grid sizes and difficulty. The final level is designed to be especially challenging.

## Game Features

- 10 playable levels
- Grid sizes ranging from 4x4 to 8x8
- Mouse-controlled path drawing
- Blue lines showing the player's path
- Numbered checkpoints that must be visited in order
- Undo the last move by returning to the previous cell
- Restart the current level by pressing R
- Automatic progression after completing a level
- A completion screen after finishing all levels

## Requirements

Python 3 and pygame-ce are required.

Install pygame-ce using:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Open a terminal in the project folder and run:

```bash
python main.py
```

## How to Play

Start from the cell numbered 1.

Hold the left mouse button and drag across adjacent cells.

Visit the numbered checkpoints in ascending order.

Every cell must be visited exactly once.

Press R to restart the current level.

Complete a level to unlock the next one.

## Game Logic

The game logic is implemented separately in `game_logic.py`.

The three main functions are:

`is_adjacent(a, b)`: Checks whether two cells are adjacent.

`can_move(path, cell, level)`: Determines whether a move is valid.

`is_solved(path, level)`: Checks whether the puzzle has been completed successfully.

## Testing

The file `test_logic.py` contains assert statements testing the three game logic functions.

Run the tests using:

```bash
python test_logic.py
```

## AI Tool Used

ChatGPT by OpenAI was used to assist with programming, debugging, game design, and improving the puzzle difficulty.

### Example AI Prompts

**Prompt 1:** "Help me create a Zip Puzzle game in Python using pygame with 10 levels and increasing grid sizes."

**Prompt 2:** "Instead of highlighting the cells, make the player's path appear as a blue line so the Solved message remains readable."

**Prompt 3:** "Make Level 10 much harder, with numbers 1 and 6 placed next to each other, while keeping the earlier levels unchanged."

## Course Information

EE103 - Introduction to Programming

Izmir Institute of Technology (IZTECH)

Electronics and Communication Engineering Department