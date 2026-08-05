import tkinter as tk
import random

# ----------------------------
# Game Settings
# ----------------------------
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
INITIAL_SPEED = 150

# Colors
BG = "black"
SNAKE = "lime"
FOOD = "red"
TEXT = "white"


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake Game")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG)
        self.canvas.pack()

        self.restart_game()

        self.root.bind("<Up>", lambda e: self.change_direction("Up"))
        self.root.bind("<Down>", lambda e: self.change_direction("Down"))
        self.root.bind("<Left>", lambda e: self.change_direction("Left"))
        self.root.bind("<Right>", lambda e: self.change_direction("Right"))

    # ----------------------------
    # Start / Restart Game
    # ----------------------------
    def restart_game(self):

        self.canvas.delete("all")

        self.snake = [(100, 100)]
        self.direction = "Right"

        self.score = 0
        self.speed = INITIAL_SPEED

        self.food = self.new_food()

        self.running = True

        self.update()

    # ----------------------------
    # Generate Food
    # ----------------------------
    def new_food(self):
        while True:
            x = random.randrange(0, WIDTH, CELL_SIZE)
            y = random.randrange(0, HEIGHT, CELL_SIZE)
            if (x, y) not in self.snake:
                return (x, y)

    # ----------------------------
    # Change Direction
    # ----------------------------
    def change_direction(self, new_dir):

        opposite = {
            "Up": "Down",
            "Down": "Up",
            "Left": "Right",
            "Right": "Left",
        }

        if opposite[new_dir] != self.direction:
            self.direction = new_dir

    # ----------------------------
    # Move Snake
    # ----------------------------
    def move(self):

        head_x, head_y = self.snake[0]

        if self.direction == "Up":
            head_y -= CELL_SIZE

        elif self.direction == "Down":
            head_y += CELL_SIZE

        elif self.direction == "Left":
            head_x -= CELL_SIZE

        elif self.direction == "Right":
            head_x += CELL_SIZE

        new_head = (head_x, head_y)

        # Wall Collision
        if (
            head_x < 0
            or head_x >= WIDTH
            or head_y < 0
            or head_y >= HEIGHT
        ):
            self.running = False
            return

        # Self Collision
        if new_head in self.snake:
            self.running = False
            return

        self.snake.insert(0, new_head)

        # Eat Food
        if new_head == self.food:
            self.score += 1
            self.food = self.new_food()

            # Increase Speed
            if self.speed > 60:
                self.speed -= 5
        else:
            self.snake.pop()

    # ----------------------------
    # Draw Everything
    # ----------------------------
    def draw(self):

        self.canvas.delete("all")

        # Food
        x, y = self.food
        self.canvas.create_rectangle(
            x,
            y,
            x + CELL_SIZE,
            y + CELL_SIZE,
            fill=FOOD,
            outline=""
        )

        # Snake
        for x, y in self.snake:
            self.canvas.create_rectangle(
                x,
                y,
                x + CELL_SIZE,
                y + CELL_SIZE,
                fill=SNAKE,
                outline=""
            )

        # Score
        self.canvas.create_text(
            60,
            15,
            text=f"Score: {self.score}",
            fill=TEXT,
            font=("Arial", 14, "bold")
        )

    # ----------------------------
    # Game Over Screen
    # ----------------------------
    def game_over(self):

        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 - 30,
            text="GAME OVER",
            fill="red",
            font=("Arial", 30, "bold"),
        )

        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 + 10,
            text=f"Final Score: {self.score}",
            fill="white",
            font=("Arial", 18),
        )

        restart_btn = tk.Button(
            self.root,
            text="Restart",
            font=("Arial", 12),
            command=self.restart_button,
        )

        self.canvas.create_window(
            WIDTH // 2,
            HEIGHT // 2 + 60,
            window=restart_btn,
        )

    def restart_button(self):
        self.restart_game()

    # ----------------------------
    # Game Loop
    # ----------------------------
    def update(self):

        if self.running:

            self.move()
            self.draw()

            self.root.after(self.speed, self.update)

        else:
            self.game_over()


# ----------------------------
# Run Game
# ----------------------------
root = tk.Tk()

game = SnakeGame(root)

root.mainloop()
