import pygame
import sys
import os

def resource_path(rel):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pong")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 40)

left_paddle = pygame.Rect(20, SCREEN_HEIGHT // 2 - 50, 10, 100)
right_paddle = pygame.Rect(SCREEN_WIDTH - 30, SCREEN_HEIGHT // 2 - 50, 10, 100)
ball = pygame.Rect(SCREEN_WIDTH // 2 - 10, SCREEN_HEIGHT // 2 - 10, 20, 20)
ball_x_speed = 4
ball_y_speed = 4
WIN_SCORE = 7

left_score = 0
right_score = 0

# Before the main game loop
BTN_SIZE = (600, 500)
start_btn_default = pygame.transform.scale(pygame.image.load(resource_path("images/start_button.png")).convert_alpha(), BTN_SIZE)
start_btn_hover = pygame.transform.scale(pygame.image.load(resource_path("images/start_button2.png")).convert_alpha(), BTN_SIZE)

btn_rect = start_btn_default.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))

def mouse_over_button(pos, rect, surface):
    if not rect.collidepoint(pos):
        return False
    rel_x = pos[0] - rect.x
    rel_y = pos[1] - rect.y
    return surface.get_at((rel_x, rel_y)).a > 0

waiting = True
while waiting:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN and mouse_over_button(event.pos, btn_rect, start_btn_default):
            waiting = False

    mouse_pos = pygame.mouse.get_pos()
    hovered = mouse_over_button(mouse_pos, btn_rect, start_btn_default)

    title_text = font.render("PONG", True, WHITE)

    screen.fill(BLACK)
    screen.blit(start_btn_hover if hovered else start_btn_default, btn_rect)
    title_rect = title_text.get_rect(centerx=SCREEN_WIDTH // 2, centery=SCREEN_HEIGHT // 2 - 100)
    screen.blit(title_text, title_rect)
    pygame.display.flip()
    clock.tick(60)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(BLACK) # background color
    pygame.draw.rect(screen, WHITE, left_paddle)
    pygame.draw.rect(screen, WHITE, right_paddle)
    pygame.draw.ellipse(screen, WHITE, ball) # ellipse inside Rect = circle

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] and left_paddle.top > 0:
        left_paddle.y -= 5
    if keys[pygame.K_s] and left_paddle.bottom < SCREEN_HEIGHT:
        left_paddle.y += 5
    
    if keys[pygame.K_UP] and right_paddle.top > 0:
        right_paddle.y -= 5
    if keys[pygame.K_DOWN] and right_paddle.bottom < SCREEN_HEIGHT:
        right_paddle.y += 5

    ball.x += ball_x_speed
    ball.y += ball_y_speed

    if ball.top <= 0 or ball.bottom >= SCREEN_HEIGHT:
        ball_y_speed *= -1
    
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_x_speed *= -1
        ball_x_speed += 1 * (ball_x_speed / abs(ball_x_speed))

    if ball.left <= 0:
        right_score += 1
        ball.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ball_x_speed = 4 * (ball_x_speed / abs(ball_x_speed)) * -1

    if ball.right >= SCREEN_WIDTH:
        left_score += 1
        ball.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        ball_x_speed = 4 * (ball_x_speed / abs(ball_x_speed)) * -1

    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (SCREEN_WIDTH // 4, 20))
    screen.blit(right_text, (SCREEN_WIDTH * 3 // 4, 20))

    if left_score >= WIN_SCORE or right_score >= WIN_SCORE:
        winner = "Left" if left_score >= WIN_SCORE else "Right"
        win_text = font.render(f"{winner} Player Wins!", True, WHITE)
        screen.blit(win_text, (SCREEN_WIDTH // 2 - 125, SCREEN_HEIGHT // 2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False

    pygame.display.flip() # refresh the screen
    clock.tick(60) # 60 FPS

pygame.quit()