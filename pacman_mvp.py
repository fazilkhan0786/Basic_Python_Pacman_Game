import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man MVP")

# Colors
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()
FPS = 10

# Pac-Man setup
pacman_size = 20
pacman_x, pacman_y = WIDTH // 2, HEIGHT // 2
pacman_speed = 20

# Enemy (ghost) setup
ghost_size = 20
ghost_x, ghost_y = random.choice(range(0, WIDTH, pacman_speed)), random.choice(range(0, HEIGHT, pacman_speed))

# Dots setup
dots = []
for i in range(10):  # 10 dots for MVP
    dots.append([random.choice(range(0, WIDTH, pacman_speed)), random.choice(range(0, HEIGHT, pacman_speed))])

score = 0
game_over = False

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if not game_over:
        # Pac-Man movement
        if keys[pygame.K_LEFT] and pacman_x > 0:
            pacman_x -= pacman_speed
        if keys[pygame.K_RIGHT] and pacman_x < WIDTH - pacman_size:
            pacman_x += pacman_speed
        if keys[pygame.K_UP] and pacman_y > 0:
            pacman_y -= pacman_speed
        if keys[pygame.K_DOWN] and pacman_y < HEIGHT - pacman_size:
            pacman_y += pacman_speed

        # Ghost simple chase AI
        if ghost_x < pacman_x:
            ghost_x += pacman_speed
        elif ghost_x > pacman_x:
            ghost_x -= pacman_speed
        if ghost_y < pacman_y:
            ghost_y += pacman_speed
        elif ghost_y > pacman_y:
            ghost_y -= pacman_speed

        # Collision with dots
        for dot in dots[:]:
            if pacman_x == dot[0] and pacman_y == dot[1]:
                dots.remove(dot)
                score += 10

        # Check win/lose
        if pacman_x == ghost_x and pacman_y == ghost_y:
            game_over = True
        if len(dots) == 0:
            game_over = True

    # Drawing
    screen.fill(BLACK)
    pygame.draw.rect(screen, YELLOW, (pacman_x, pacman_y, pacman_size, pacman_size))
    pygame.draw.rect(screen, RED, (ghost_x, ghost_y, ghost_size, ghost_size))
    for dot in dots:
        pygame.draw.circle(screen, WHITE, (dot[0] + pacman_size // 2, dot[1] + pacman_size // 2), 5)

    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    if game_over:
        msg = "YOU WIN!" if len(dots) == 0 else "GAME OVER!"
        text = font.render(msg, True, WHITE)
        screen.blit(text, (WIDTH // 2 - 80, HEIGHT // 2))

    pygame.display.flip()
    clock.tick(FPS)