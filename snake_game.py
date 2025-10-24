#!/usr/bin/env python3
"""
Simple Snake Game
A classic terminal-based snake game using Python curses library.
"""

import curses
import random
from collections import deque

class SnakeGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.stdscr.nodelay(1)
        self.stdscr.timeout(100)
        curses.curs_set(0)

        # Get screen dimensions
        self.height, self.width = self.stdscr.getmaxyx()

        # Game boundaries
        self.game_height = min(20, self.height - 4)
        self.game_width = min(50, self.width - 4)
        self.start_y = 2
        self.start_x = 2

        # Create game window
        self.win = curses.newwin(self.game_height, self.game_width,
                                 self.start_y, self.start_x)
        self.win.keypad(1)
        self.win.timeout(100)
        self.win.border()

        # Initialize game state
        self.reset_game()

    def reset_game(self):
        """Reset the game to initial state"""
        # Snake starts in the middle
        start_y = self.game_height // 2
        start_x = self.game_width // 2

        self.snake = deque([
            [start_y, start_x],
            [start_y, start_x - 1],
            [start_y, start_x - 2]
        ])

        self.direction = curses.KEY_RIGHT
        self.score = 0
        self.game_over = False

        # Place first food
        self.place_food()

    def place_food(self):
        """Place food at random position"""
        while True:
            self.food = [
                random.randint(1, self.game_height - 2),
                random.randint(1, self.game_width - 2)
            ]
            if self.food not in self.snake:
                break

    def draw(self):
        """Draw the game state"""
        self.win.border()

        # Draw snake
        for i, segment in enumerate(self.snake):
            if i == 0:
                self.win.addch(segment[0], segment[1], '●')  # Head
            else:
                self.win.addch(segment[0], segment[1], '○')  # Body

        # Draw food
        self.win.addch(self.food[0], self.food[1], '★')

        # Draw score
        score_text = f" Score: {self.score} "
        self.stdscr.addstr(0, 2, score_text)

        # Draw instructions
        instructions = "Arrow keys to move | Q to quit | R to restart"
        self.stdscr.addstr(self.start_y + self.game_height + 1, 2, instructions)

        self.win.refresh()
        self.stdscr.refresh()

    def get_input(self):
        """Get user input"""
        key = self.win.getch()

        if key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            # Prevent 180-degree turns
            opposite = {
                curses.KEY_UP: curses.KEY_DOWN,
                curses.KEY_DOWN: curses.KEY_UP,
                curses.KEY_LEFT: curses.KEY_RIGHT,
                curses.KEY_RIGHT: curses.KEY_LEFT
            }
            if key != opposite[self.direction]:
                self.direction = key

        return key

    def update(self):
        """Update game state"""
        if self.game_over:
            return

        # Calculate new head position
        head = self.snake[0].copy()

        if self.direction == curses.KEY_UP:
            head[0] -= 1
        elif self.direction == curses.KEY_DOWN:
            head[0] += 1
        elif self.direction == curses.KEY_LEFT:
            head[1] -= 1
        elif self.direction == curses.KEY_RIGHT:
            head[1] += 1

        # Check collision with walls
        if (head[0] <= 0 or head[0] >= self.game_height - 1 or
            head[1] <= 0 or head[1] >= self.game_width - 1):
            self.game_over = True
            return

        # Check collision with self
        if head in self.snake:
            self.game_over = True
            return

        # Add new head
        self.snake.appendleft(head)

        # Check if food eaten
        if head == self.food:
            self.score += 10
            self.place_food()
            # Snake grows (don't remove tail)
        else:
            # Remove tail (snake moves)
            self.snake.pop()

    def show_game_over(self):
        """Display game over message"""
        game_over_text = " GAME OVER! "
        final_score = f" Final Score: {self.score} "
        restart_text = " Press R to restart or Q to quit "

        y = self.game_height // 2
        x = (self.game_width - len(game_over_text)) // 2

        self.win.addstr(y, x, game_over_text, curses.A_BOLD)
        self.win.addstr(y + 1, (self.game_width - len(final_score)) // 2, final_score)
        self.win.addstr(y + 2, (self.game_width - len(restart_text)) // 2, restart_text)
        self.win.refresh()

    def run(self):
        """Main game loop"""
        while True:
            key = self.get_input()

            # Handle quit
            if key == ord('q') or key == ord('Q'):
                break

            # Handle restart
            if key == ord('r') or key == ord('R'):
                self.reset_game()

            if not self.game_over:
                self.update()
                self.draw()
            else:
                self.show_game_over()

def main(stdscr):
    """Main entry point"""
    game = SnakeGame(stdscr)
    game.run()

if __name__ == "__main__":
    curses.wrapper(main)
