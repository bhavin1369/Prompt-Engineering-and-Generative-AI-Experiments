# Snake Game using Tkinter (Python 3.14)

## Objective

Create a Snake Game in Python using **Tkinter** (built into Python),
without requiring Pygame.

## Requirements

-   Score system
-   Increasing speed
-   Game over screen
-   Restart button
-   Clean, commented code

## Tools Used

-   Python 3.14
-   Tkinter
-   Random module

## How to Run

1.  Save the Python code as `snake_game.py`.
2.  Open a terminal in the project folder.
3.  Run:

``` bash
python snake_game.py
```

## Game Controls

-   ↑ : Move Up
-   ↓ : Move Down
-   ← : Move Left
-   → : Move Right
-   Click **Restart** after Game Over to play again.

## Features

-   Displays the current score.
-   Snake grows after eating food.
-   Speed increases as the score increases.
-   Detects wall and self collisions.
-   Shows a Game Over screen.
-   Restart button starts a new game.
-   Simple and well-commented code.

## Working

1.  The snake starts with one block.
2.  Food appears at a random location.
3.  When the snake eats food:
    -   Score increases by 1.
    -   Snake length increases.
    -   Game speed gradually increases.
4.  The game ends if the snake:
    -   Hits a wall.
    -   Hits its own body.
5.  Press the **Restart** button to begin a new game.

## Advantages

-   Works with Python 3.14.
-   No external libraries required.
-   Easy to understand and modify.
-   Suitable for beginners and academic projects.

## Conclusion

This Snake Game demonstrates the fundamentals of Python game development
using Tkinter. It includes scoring, increasing difficulty, collision
detection, a game over screen, and restart functionality, making it a
complete beginner-friendly game project.
