import pygame
import time
import random

# Initialize pygame
pygame.init()

# Screen size
WIDTH, HEIGHT = 1200, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game')

# Colors
BLACK = (0, 0, 0)
WHITE = (200, 255, 255)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Snake variables
block_size = 20
snake_speed = 15
clock = pygame.time.Clock()

# Font
font_style = pygame.font.SysFont(None, 50)
score_font = pygame.font.SysFont(None, 35)

# Display score
def display_score(score):
    value = score_font.render(f"Score: {score}", True, WHITE)
    win.blit(value, [0, 0])

# Draw the snake
def draw_snake(block_size, snake_list):
    for block in snake_list:
        pygame.draw.rect(win, GREEN, [block[0], block[1], block_size, block_size])

# Message on game over
def display_message(msg, color):
    text = font_style.render(msg, True, color)
    win.blit(text, [WIDTH // 6, HEIGHT // 3])

# Main game loop
def game_loop():
    game_over = False
    game_close = False

    # Starting position of snake
    x, y = WIDTH // 2, HEIGHT // 2
    dx, dy = 0, 0

    snake_list = []
    snake_length = 1

    # Random food position
    food_x = round(random.randrange(0, WIDTH - block_size) / block_size) * block_size
    food_y = round(random.randrange(0, HEIGHT - block_size) / block_size) * block_size

    while not game_over:
        while game_close:
            win.fill(BLACK)
            display_message("Game Over! Press Q-Quit or C-Play Again", RED)
            display_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        # Movement controls
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx, dy = -block_size, 0
                elif event.key == pygame.K_RIGHT:
                    dx, dy = block_size, 0
                elif event.key == pygame.K_UP:
                    dx, dy = 0, -block_size
                elif event.key == pygame.K_DOWN:
                    dx, dy = 0, block_size

        # Boundaries check (game over condition)
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        x += dx
        y += dy
        win.fill(BLACK)
        pygame.draw.rect(win, RED, [food_x, food_y, block_size, block_size])

        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        # Snake collides with itself
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(block_size, snake_list)
        display_score(snake_length - 1)

        pygame.display.update()

        # Snake eats food
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, WIDTH - block_size) / block_size) * block_size
            food_y = round(random.randrange(0, HEIGHT - block_size) / block_size) * block_size
            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Run the game
game_loop()
