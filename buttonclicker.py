#button clickers for pygame!
# we will do this on each tile for minesweeper board in a 10 by 10 sized board!
# this file will eventually be merged with the other class/main .py files 
#DUSTIN LE
#created 9/5/2025
#note: this is not a full program as stated before that some (or most) of this code will be merged with the other files!
#may reference some tutorials!

import pygame
import sys


pygame.init()
width, height = (200,300)
screen = pygame.display.set_mode((width, height))

WHITE = (255, 255, 255)
BLUE = (0, 0, 0)
GRAY = (30, 30, 30)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Minesweeper prototype file")

# Board data: 0 = hidden, 1 = revealed
board = [[0 for _ in range(columns)] for _ in range(rows)]

# --- Game loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # left click
                tile = tile_event(event.pos)
                if tile:
                    r, c = tile
                    board[r][c] = 1  # reveal this tile
            elif event.button == 3:  # right click
                # handle flags
                pass

    screen.fill((0, 0, 0))
    board()
    pygame.display.flip()