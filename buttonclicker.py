#button clickers for pygame!
# we will do this on each tile for minesweeper board in a 10 by 10 sized board!
# this file will eventually be merged with the other class/main .py files 
#DUSTIN LE
#created 9/5/2025
#note: this is not a full program as stated before that some (or most) of this code will be merged with the other files!
#may reference some tutorials!

import pygame
import sys

class Button:
    def __init__ (self,x,y,image):
        width = image.get_width()
        height = image.get_height()
        self.image=image
        self.rect =self.image.get_rect()
        self.rect.topleft = (x,y)
    def draw(self):
        screen.blit(self.image, (self.rec.x,self.rect.y))

CELL_SIZE = 500
width = 10
height=10
MARGIN = 4
BG = (200, 200, 200)
CELL_CLOSED = (160, 160, 160)
CELL_OPEN = (220, 220, 220)
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Minesweeper Buttons")
clock = pygame.time.Clock()
from random import uniform, randint 
def check_neighbors (self, x,y)
    total_mines = 0
    for x in range (-1,2):
        for y in range(-1,2):
            pass
class Board:
    def __init__ (self):
        self.board_surface = pygame.Surface((width,height))
        self.board_list=[[Tile(col,row,tile_empty, ".")for row in range(ROWS)]for col in range(COLS)]
pygame.init()

def drawgrid()
    screen.fill(BG) 
    for y in range (GRID_H)
        for x in range (GRID_W)
              rect = pygame.Rect(
                MARGIN + x * (CELL_SIZE + MARGIN),
                MARGIN + y * (CELL_SIZE + MARGIN),
                CELL_SIZE,
                CELL_SIZE
            )
            color = CELL_OPEN if grid[y][x] else CELL_CLOSED
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (80, 80, 80), rect, 2)
        
def celllocation(pos):
    mx, my = pos
    for y in range(GRID_H):
        for x in range(GRID_W):
            rect = pygame.Rect(
                MARGIN + x * (CELL_SIZE + MARGIN),
                MARGIN + y * (CELL_SIZE + MARGIN),
                CELL_SIZE,
                CELL_SIZE
            )
            if rect.collidepoint(mx, my):
                return x, y
    return None

pygame.init()
screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption("Minesweeper Buttons")
clock = pygame.time.Clock()

grid = [[False for _ in range(GRID_W)] for _ in range(GRID_H)]  # False=closed, True=open
