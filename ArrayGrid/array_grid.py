"""
File_name: array_grid.py
Description: Defines and runs the array grid game. The game consists of a grid of squares.
Upon single click on the grid, the square changes color.
__copyright__: "Copyright (c) 2026 by Pranathi N, all rights reserved.
__author_: Pranathi N"
__modified__: "Initial check-in 1/6/2026"
"""

import pygame


# Define Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Define Sizes
WIDTH = 20
HEIGHT = 20
MARGIN = 5
CELLS = 10

# Create a 2D list. The list will hold each cell
grid: list[list[int]] = []

for row in range(CELLS):
    grid.append([])
    for column in range(CELLS):
        grid[row].append(0)
grid[1][5] = 1

# Initialize Pygame and create a window
pygame.init()
WINDOW_SIZE = [255, 255]
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption("Array Grid")
done = False
clock = pygame.time.Clock()

# Main Game Loop
while not done:
    for event in pygame.event.get():
        # Close Window check
        if event.type == pygame.QUIT:
            done = True
        # Change the color of the cell once we click on the screen
        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            column = pos[0] // (WIDTH + MARGIN)
            row = pos[1] // (HEIGHT + MARGIN)
            grid[row][column] = 1
            print("Click: ", pos, "Grid coordinates: ", row, column)

    # Screen background
    screen.fill(BLACK)

    # Draw the grid
    for row in range(CELLS):
        for column in range(CELLS):
            color = WHITE
            if grid[row][column] == 1:
                color = GREEN
            pygame.draw.rect(screen,
                             color,
                             [(MARGIN + WIDTH)*column + MARGIN,
                              (MARGIN + HEIGHT)*row + MARGIN,
                              WIDTH,
                              HEIGHT,
                              ])
            

    # Set frames
    clock.tick(60)
    pygame.display.flip()

# Quit Pygame
pygame.quit()