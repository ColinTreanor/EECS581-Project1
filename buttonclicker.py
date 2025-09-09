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

cell_size = 500
width = 10
height=10
margins = 4
BG = (200, 200, 200)
closedcell = (160, 160, 160)
opencell = (220, 220, 220)
TEXT = (10, 10, 10)
pygame.init()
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


def drawgrid()
    screen.fill(BG) 
    for y in range (height)
        for x in range (width)
              rect = pygame.Rect(
                margins + x * (cell_size + margins),
                margins + y * (cell_size + margins),
                cell_size,
                cell_size
            )
            color = opencell if grid[y][x] else closedcell
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (80, 80, 80), rect, 2)
        
def celllocation(pos):
    mx, my = pos
    for y in range(height):
        for x in range(width):
            rect = pygame.Rect(
                margins + x * (cell_size + margins),
                margins + y * (cell_size + margins),
                cell_size,
                cell_size
            )
            if rect.collidepoint(mx, my):
                return x, y
    return None

pygame.init()
screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption("Minesweeper Buttons")
font = pygame.font.SysFont(None, 24)

clock = pygame.time.Clock()

grid = [[False for _ in range(width)] for _ in range(GRID_H)]  # False=closed, True=open
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # left click
            mx, my = event.pos
            # translate mouse pos to grid coords
            gx = (mx - margins) // cell_size
            gy = (my - margins) // cell_size
            if 0 <= gx < width and 0 <= gy < height:
                print(f"Clicked cell at ({gx}, {gy})")
                grid[gy][gx]["open"] = True
pygame.quit()
sys.exit()