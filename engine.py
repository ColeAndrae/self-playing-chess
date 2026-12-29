from pathlib import Path

import pygame


IMAGE_DIR = Path(__file__).resolve().parent / "images"
TILE_SIZE = 100
BOARD_SIZE = 8 * TILE_SIZE
VERTICAL_MARGIN = 80

BACKGROUND_COLOR = (30, 30, 30)
LIGHT_TILE_COLOR = (240, 217, 181)
DARK_TILE_COLOR = (181, 136, 99)


pygame.init()
pygame.display.set_caption("chess")
screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE + 2 * VERTICAL_MARGIN))
clock = pygame.time.Clock()
running = True

black_rook = pygame.image.load(IMAGE_DIR / "black_rook.svg").convert_alpha()
black_knight = pygame.image.load(IMAGE_DIR / "black_knight.svg").convert_alpha()
black_bishop = pygame.image.load(IMAGE_DIR / "black_bishop.svg").convert_alpha()
black_queen = pygame.image.load(IMAGE_DIR / "black_queen.svg").convert_alpha()
black_king = pygame.image.load(IMAGE_DIR / "black_king.svg").convert_alpha()
black_pawn = pygame.image.load(IMAGE_DIR / "black_pawn.svg").convert_alpha()

white_rook = pygame.image.load(IMAGE_DIR / "white_rook.svg").convert_alpha()
white_knight = pygame.image.load(IMAGE_DIR / "white_knight.svg").convert_alpha()
white_bishop = pygame.image.load(IMAGE_DIR / "white_bishop.svg").convert_alpha()
white_queen = pygame.image.load(IMAGE_DIR / "white_queen.svg").convert_alpha()
white_king = pygame.image.load(IMAGE_DIR / "white_king.svg").convert_alpha()
white_pawn = pygame.image.load(IMAGE_DIR / "white_pawn.svg").convert_alpha()

current_state = [['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
                 ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
                 ['x', 'x', 'x', 'x', 'x', 'x', 'x', 'x'],
                 ['x', 'x', 'x', 'x', 'x', 'x', 'x', 'x'],
                 ['x', 'x', 'x', 'x', 'x', 'x', 'x', 'x'],
                 ['x', 'x', 'x', 'x', 'x', 'x', 'x', 'x'],
                 ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
                 ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']]


PIECE_MAP = {'r' : black_rook,
             'n' : black_knight,
             'b' : black_bishop,
             'q' : black_queen,
             'k' : black_king,
             'p' : black_pawn,
             'R' : white_rook,
             'N' : white_knight,
             'B' : white_bishop,
             'Q' : white_queen,
             'K' : white_king,
             'P' : white_pawn}

for key in PIECE_MAP:
    PIECE_MAP[key] = pygame.transform.smoothscale(PIECE_MAP[key], (TILE_SIZE, TILE_SIZE))


def render():
    for r in range(8):
        for c in range(8):
            x = c * TILE_SIZE
            y = r * TILE_SIZE + VERTICAL_MARGIN
            tile = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
            if (r + c) % 2:
                pygame.draw.rect(screen, DARK_TILE_COLOR, tile)
            else:
                pygame.draw.rect(screen, LIGHT_TILE_COLOR, tile)
            if current_state[r][c] in PIECE_MAP:
                screen.blit(PIECE_MAP[current_state[r][c]], (x, y))


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False

    screen.fill(BACKGROUND_COLOR)

    render()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
