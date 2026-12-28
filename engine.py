import pygame


TILE_SIZE = 100

LIGHT_TILE_COLOR = (240, 217, 181)
DARK_TILE_COLOR = (181, 136, 99)


pygame.init()
pygame.display.set_caption("chess")
screen = pygame.display.set_mode((800, 960))
clock = pygame.time.Clock()
running = True


def draw_board():
    for r in range(0, 800, TILE_SIZE):
        for c in range(0, 800, TILE_SIZE):
            tile = pygame.Rect(r, c + 80, TILE_SIZE, TILE_SIZE)
            if ((r + c) / TILE_SIZE) % 2:
                pygame.draw.rect(screen, DARK_TILE_COLOR, tile)
            else:
                pygame.draw.rect(screen, LIGHT_TILE_COLOR, tile)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False

    screen.fill((30, 30, 30))

    draw_board()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
