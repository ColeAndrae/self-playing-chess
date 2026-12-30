import pygame
from pathlib import Path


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

state = [['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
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


def is_opponent(player, r, c):
    if player == "black":
        return state[r][c] in ('R', 'N', 'B', 'K', 'Q', 'P')
    else:
        return state[r][c] in ('r', 'n', 'b', 'k', 'q', 'p')


def is_open(player, r, c):
    return is_opponent(player, r, c) or state[r][c] == 'x'


def get_rook_moves(player, r, c):

    moves = []

    x, y = r + 1, c
    while x < 8:
        if not is_opponent(player, x, y) and state[x][y] != 'x':
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x + 1, y

    x, y = r - 1, c
    while x >= 0:
        if not is_opponent(player, x, y) and state[x][y] != 'x':
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x - 1, y

    x, y = r, c + 1
    while y < 8:
        if not is_opponent(player, x, y) and state[x][y] != 'x':
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x, y + 1

    x, y = r, c - 1
    while y >= 0:
        if not is_opponent(player, x, y) and state[x][y] != 'x':
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x, y - 1

    return moves


def get_knight_moves(player, r, c):

    moves = []

    if r > 1 and c < 7 and is_open(player, r - 2, c + 1):
        moves.append((r, c, r - 2, c + 1))
    if r > 0 and c < 6 and is_open(player, r - 1, c + 2):
        moves.append((r, c, r - 1, c + 2))
    if r < 7 and c < 6 and is_open(player, r + 1, c + 2):
        moves.append((r, c, r + 1, c + 2))
    if r < 6 and c < 7 and is_open(player, r + 2, c + 1):
        moves.append((r, c, r + 2, c + 1))
    if r < 6 and c > 0 and is_open(player, r + 2, c - 1):
        moves.append((r, c, r + 2, c - 1))
    if r < 7 and c > 1 and is_open(player, r + 1, c - 2):
        moves.append((r, c, r + 1, c - 2))
    if r > 0 and c > 1 and is_open(player, r - 1, c - 2):
        moves.append((r, c, r - 1, c - 2))
    if r > 1 and c > 0 and is_open(player, r - 2, c - 1):
        moves.append((r, c, r - 2, c - 1))

    return moves


def get_bishop_moves(player, r, c):

    moves = []

    x, y = r - 1, c + 1
    while x >= 0 and y < 8:
        if not is_open(player, x, y):
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x - 1, y + 1

    x, y = r + 1, c + 1
    while x < 8 and y < 8:
        if not is_open(player, x, y):
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x + 1, y + 1

    x, y = r + 1, c - 1
    while x < 8 and y >= 0:
        if not is_open(player, x, y):
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x + 1, y - 1

    x, y = r - 1, c - 1
    while x >= 0 and y >= 0:
        if not is_open(player, x, y):
            break
        moves.append((r, c, x, y))
        if is_opponent(player, x, y):
            break
        x, y = x - 1, y - 1

    return moves


def get_queen_moves(player, r, c):
    return get_rook_moves(player, r, c) + get_bishop_moves(player, r, c)


def get_king_moves(player, r, c):

    moves = []

    if r > 0 and c < 7 and is_open(player, r - 1, c + 1):
        moves.append((r, c, r - 1, c + 1))
    if c < 7 and is_open(player, r, c + 1):
        moves.append((r, c, r, c + 1))
    if r < 7 and c < 7 and is_open(player, r + 1, c + 1):
        moves.append((r, c, r + 1, c + 1))
    if r < 7 and is_open(player, r + 1, c):
        moves.append((r, c, r + 1, c))
    if r < 7 and c > 0 and is_open(player, r + 1, c - 1):
        moves.append((r, c, r + 1, c - 1))
    if c > 0 and is_open(player, r, c - 1):
        moves.append((r, c, r, c - 1))
    if r > 0 and c > 0 and is_open(player, r - 1, c - 1):
        moves.append((r, c, r - 1, c - 1))
    if r > 0 and is_open(player, r - 1, c):
        moves.append((r, c, r - 1, c))

    return moves


def get_pawn_moves(player, r, c):

    moves = []

    if player == "white":
        if r > 0 and state[r - 1][c] == 'x':
            moves.append((r, c, r - 1, c))
            if r == 6 and state[r - 2][c] == 'x':
                moves.append((r, c, r - 2, c))
        if r > 0 and c > 0 and is_opponent(player, r - 1, c - 1):
            moves.append((r, c, r - 1, c - 1))
        if r > 0 and c < 7 and is_opponent(player, r - 1, c + 1):
            moves.append((r, c, r - 1, c + 1))

    if player == "black":
        if r < 7 and state[r + 1][c] == 'x':
            moves.append((r, c, r + 1, c))
            if r == 1 and state[r + 2][c] == 'x':
                moves.append((r, c, r + 2, c))
        if r < 7 and c > 0 and is_opponent(player, r + 1, c - 1):
            moves.append((r, c, r + 1, c - 1))
        if r < 7 and c < 7 and is_opponent(player, r + 1, c + 1):
            moves.append((r, c, r + 1, c + 1))

    return moves


def find_king(player):
    for r in range(8):
        for c in range(8):
            if player == "white" and state[r][c] == 'K':
                return (r, c)
            if player == "black" and state[r][c] == 'k':
                return (r, c)
    return (-1, -1)


def get_moves(player, check_scan=False):

    moves = []

    for r in range(8):
        for c in range(8):

            if state[r][c] == 'P' and player == "white":
                moves += get_pawn_moves(player, r, c)
            if state[r][c] == 'R' and player == "white":
                moves += get_rook_moves(player, r, c)
            if state[r][c] == "N" and player == "white":
                moves += get_knight_moves(player, r, c)
            if state[r][c] == "B" and player == "white":
                moves += get_bishop_moves(player, r, c)
            if state[r][c] == "Q" and player == "white":
                moves += get_queen_moves(player, r, c)
            if state[r][c] == "K" and player == "white":
                moves += get_king_moves(player, r, c)

            if state[r][c] == 'p' and player == "black":
                moves += get_pawn_moves(player, r, c)
            if state[r][c] == 'r' and player == "black":
                moves += get_rook_moves(player, r, c)
            if state[r][c] == "n" and player == "black":
                moves += get_knight_moves(player, r, c)
            if state[r][c] == "b" and player == "black":
                moves += get_bishop_moves(player, r, c)
            if state[r][c] == "q" and player == "black":
                moves += get_queen_moves(player, r, c)
            if state[r][c] == "k" and player == "black":
                moves += get_king_moves(player, r, c)

    legal_moves = []

    if not check_scan:
        temp_state = [row[:] for row in state]
        for move in moves:
            play_move(move)
            king_pos = find_king(player)
            opponent_moves = get_moves("black" if player == "white" else "white", True)
            opponent_move_ends = [(r2, c2) for _, _, r2, c2 in opponent_moves]
            state[:] = [row[:] for row in temp_state]
            if king_pos in opponent_move_ends:
                continue
            legal_moves.append(move)

    return moves if check_scan else legal_moves


def play_move(move):
    r1, c1, r2, c2 = move
    state[r2][c2] = state[r1][c1]
    state[r1][c1] = 'x'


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
            if state[r][c] in PIECE_MAP:
                screen.blit(PIECE_MAP[state[r][c]], (x, y))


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
