"""
Functions:
drawStartMenu -> draws the start page
drawGameboard -> after player starts the game this function draws the main grid
drawEndScreen -> display the winning screen
drawGameOver -> display the game over screen
startGame -> initialize the game
Inputs: User will select the number of bombs on the start page
Outputs: Playable minesweeper front end
Authors: Colin Treanor, Riley Anderson, Hannah Smith
"""

import pygame
import pygame_widgets
from grid import Grid
from pygame_widgets.dropdown import Dropdown

# header module
from header import init_header, draw_header
import time

pygame.init()

# -----------------
# render variables
# -----------------
gameHeight = 10
gameWidth = 10
gameSize = 500
padding = 50
cellSize = gameSize // gameWidth

# header height + full window height
HEADER_HEIGHT = 150
displaySize = gameSize + padding * 2     # board width
WINDOW_HEIGHT = HEADER_HEIGHT + displaySize

# sprite group & grid
all_cells = pygame.sprite.Group()
grid = Grid()

# window
gameDisplay = pygame.display.set_mode((displaySize, WINDOW_HEIGHT))
pygame.display.set_caption("Minesweeper")

# dropdown for bomb count (shifted down by header so it sits in the play area)
dropdown = Dropdown(
    gameDisplay, (displaySize // 2) + 100, HEADER_HEIGHT + (displaySize // 2) - 175, 60, 40,
    name='Bombs',
    choices=['10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20'],
    borderRadius=3,
    colour=(255, 255, 255),
    direction='down',
    textHAlign='left'
)

MENU = True
GAME = False
GAMEOVER = False
WIN = False

# button (also shifted below the header)
startButton = pygame.Rect((displaySize // 2) - 125, HEADER_HEIGHT + 125, 200, 60)

# -----------------
# header state
# -----------------
buoys_left = 5
start_time = 0.0

# header setup
init_header(displaySize, HEADER_HEIGHT)  # load/scale header assets once


def drawStartMenu():
    title = pygame.font.SysFont('Impact', 60).render("Minesweeper", True, (0, 0, 0))
    startText = pygame.font.SysFont('Impact', 30).render("Start", True, (0, 0, 0))

    # Background of the play area
    gameDisplay.fill((200, 200, 200))
    pygame.draw.rect(gameDisplay, (220, 220, 220),
                     (0, HEADER_HEIGHT, displaySize, displaySize))

    # Start button
    mouse_pos = pygame.mouse.get_pos()
    if startButton.collidepoint(mouse_pos):
        pygame.draw.rect(gameDisplay, (0, 150, 255), startButton)
    else:
        pygame.draw.rect(gameDisplay, (0, 100, 255), startButton)

    gameDisplay.blit(title, (displaySize // 2 - title.get_width() // 2, HEADER_HEIGHT + 25))
    gameDisplay.blit(startText, (startButton.centerx - startText.get_width() // 2,
                                 startButton.centery - startText.get_height() // 2))


def drawGameboard():
    font = pygame.font.SysFont('Comic Sans MS', 16)

    # Fill play area background
    pygame.draw.rect(gameDisplay, (255, 255, 255),
                     (padding, HEADER_HEIGHT + padding, gameSize, gameSize))

    # Grid lines (NOTE the +HEADER_HEIGHT in Y)
    for x in range(0, gameSize + 1, cellSize):
        pygame.draw.line(
            gameDisplay, (0, 0, 0),
            (padding + x, HEADER_HEIGHT + padding),
            (padding + x, HEADER_HEIGHT + padding + gameSize)
        )
    for y in range(0, gameSize + 1, cellSize):
        pygame.draw.line(
            gameDisplay, (0, 0, 0),
            (padding, HEADER_HEIGHT + padding + y),
            (padding + gameSize, HEADER_HEIGHT + padding + y)
        )

    # Column labels (A-J)
    for i in range(10):
        label = chr(ord('A') + i)
        ts = font.render(label, True, (0, 0, 0))
        x_pos = padding + (i * cellSize) + (cellSize // 2) - (ts.get_width() // 2)
        y_pos = HEADER_HEIGHT + padding - 20
        gameDisplay.blit(ts, (x_pos, y_pos))

    # Row labels (1-10)
    for i in range(10):
        label = str(i + 1)
        ts = font.render(label, True, (0, 0, 0))
        x_pos = padding - 30
        y_pos = HEADER_HEIGHT + padding + (i * cellSize) + (cellSize // 2) - (ts.get_height() // 2)
        gameDisplay.blit(ts, (x_pos, y_pos))


def drawEndScreen():
    gameDisplay.fill((200, 200, 200))
    text = pygame.font.Font(None, 60).render("YOU WIN", True, (0, 0, 0))
    gameDisplay.blit(text, (displaySize // 2 - 125, HEADER_HEIGHT + displaySize // 2))


def drawGameOver():
    text = pygame.font.Font(None, 60).render("GAME OVER", True, (0, 0, 0))
    gameDisplay.blit(text, (displaySize // 2 - 125, HEADER_HEIGHT + displaySize // 2))


def startGame():
    global all_cells, start_time, buoys_left
    all_cells.empty()

    # Build sprite positions with the header offset in Y.
    # IMPORTANT: Grid.make_grid flips coord -> Cell(coord[1], coord[0]).
    # We want Cell to receive (x, HEADER_HEIGHT + y) so rect=(x, HEADER_HEIGHT + y).
    mouse_coords = []
    for x in range(padding, padding + gameSize, cellSize):
        for y in range(padding, padding + gameSize, cellSize):
            mouse_coords.append((HEADER_HEIGHT + y, x))  # <-- header offset goes in FIRST slot

    grid.make_grid(mouse_coords)
    for cell in grid.cell_list:
        all_cells.add(cell)

    # header state
    start_time = time.time()  # use time.time() consistently with header
    buoys_left = 5


# Initial paint
gameDisplay.fill((200, 200, 200))

running = True
numBombs = None

while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

        if MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(event.pos):
                    numBombs = dropdown.getSelected()
                    dropdown = None
                    startGame()
                    drawGameboard()
                    MENU = False
                    GAME = True
                    if numBombs is not None:
                        try:
                            buoys_left = int(numBombs)
                        except Exception:
                            buoys_left = 5
                    break

        elif GAME:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Adjust mouse Y by header to map to grid coords
                adj_pos = (event.pos[0], event.pos[1] - HEADER_HEIGHT)

                if event.button == 1:
                    mc = grid.mouse_coord(adj_pos)
                    if mc is not None:
                        if numBombs is not None:
                            grid.flood_revel(mc, int(numBombs))
                        else:
                            grid.flood_revel(mc)
                    # else click was outside the grid; ignore safely

                if event.button == 3:  # toggle flag; update buoy count
                    mc = grid.mouse_coord(adj_pos)
                    if mc is not None:
                        cell = grid.get_cell(mc)
                        was_flagged = cell.flagged
                        grid.flag(mc)
                        if not was_flagged and cell.flagged:
                            buoys_left = max(0, buoys_left - 1)
                        elif was_flagged and not cell.flagged:
                            buoys_left += 1

    # --- state screens / game draw ---
    if MENU:
        drawStartMenu()
        pygame_widgets.update(events)

    elif GAMEOVER:
        drawGameOver()

    elif WIN:
        drawEndScreen()

    else:
        if grid.check_win():
            WIN = True
            GAME = False
        elif grid.check_lose():
            GAMEOVER = True
            GAME = False

        all_cells.clear(gameDisplay, gameDisplay)
        all_cells.update()
        all_cells.draw(gameDisplay)

    # Always draw the header last so it stays on top
    draw_header(gameDisplay, buoys_left, start_time, displaySize, HEADER_HEIGHT)

    pygame.display.flip()

pygame.quit()
