import pygame
import sys
import random

WIDTH, HEIGHT = 900, 500
FPS = 60
PADDLE_WIDTH, PADDLE_HEIGHT = 12, 100
BALL_RADIUS = 9
WIN_SCORE = 7

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()
pygame.display.set_caption("Tenis (Ikki o'yinchi)")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
large_font = pygame.font.SysFont(None, 64)

class Paddle:
    def __init__(self, x):
        self.x = x
        self.y = HEIGHT // 2 - PADDLE_HEIGHT // 2
        self.speed = 6
        self.rect = pygame.Rect(self.x, self.y, PADDLE_WIDTH, PADDLE_HEIGHT)

    def move(self, dy):
        self.y += dy * self.speed
        # chegaralash
        if self.y < 0:
            self.y = 0
        if self.y + PADDLE_HEIGHT > HEIGHT:
            self.y = HEIGHT - PADDLE_HEIGHT
        self.rect.y = self.y

    def draw(self, surf):
        pygame.draw.rect(surf, WHITE, self.rect)


class Ball:
    def __init__(self):
        self.reset()

    def reset(self, direction=None):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2

        vx = random.choice([-5, 5]) if direction is None else (6 * direction)
        vy = random.uniform(-3, 3)
        self.vx = vx
        self.vy = vy

    def update(self, left_paddle, right_paddle):
        self.x += self.vx
        self.y += self.vy

        if self.y - BALL_RADIUS <= 0:
            self.y = BALL_RADIUS
            self.vy *= -1
        if self.y + BALL_RADIUS >= HEIGHT:
            self.y = HEIGHT - BALL_RADIUS
            self.vy *= -1

        if left_paddle.rect.collidepoint(self.x - BALL_RADIUS, self.y):
            self.x = left_paddle.rect.right + BALL_RADIUS
            self.vx *= -1.05 
            offset = (self.y - left_paddle.y) / PADDLE_HEIGHT - 0.5
            self.vy += offset * 5

        if right_paddle.rect.collidepoint(self.x + BALL_RADIUS, self.y):
            self.x = right_paddle.rect.left - BALL_RADIUS
            self.vx *= -1.05
            offset = (self.y - right_paddle.y) / PADDLE_HEIGHT - 0.5
            self.vy += offset * 5

    def draw(self, surf):
        pygame.draw.circle(surf, WHITE, (int(self.x), int(self.y)), BALL_RADIUS)

left = Paddle(20)
right = Paddle(WIDTH - 20 - PADDLE_WIDTH)
ball = Ball()
left_score = 0
right_score = 0

paused = False
winner = None


def draw_center_line(surf):
    for i in range(10, HEIGHT, 30):
        pygame.draw.rect(surf, WHITE, (WIDTH//2 - 2, i, 4, 20))


def draw_hud():
    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (WIDTH//4 - left_text.get_width()//2, 20))
    screen.blit(right_text, (WIDTH*3//4 - right_text.get_width()//2, 20))

    help_text = font.render('W/S - chap | Up/Down - o`ng | R - qayta | Esc - chiqish', True, WHITE)
    screen.blit(help_text, (WIDTH//2 - help_text.get_width()//2, HEIGHT - 40))

running = True
while running:
    dt = clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_r:
                left_score = 0
                right_score = 0
                ball.reset()
                winner = None

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left.move(-1)
    if keys[pygame.K_s]:
        left.move(1)
    if keys[pygame.K_UP]:
        right.move(-1)
    if keys[pygame.K_DOWN]:
        right.move(1)

    if winner is None:
        ball.update(left, right)

        if ball.x < 0:
            right_score += 1
wsswss
    draw_center_line(screen)
    left.draw(screen)
    right.draw(screen)
    ball.draw(screen)
    draw_hud()

    if winner:
        wtext = large_font.render(winner, True, WHITE)
        screen.blit(wtext, (WIDTH//2 - wtext.get_width()//2, HEIGHT//2 - wtext.get_height()//2))
        sub = font.render('R - qayta boshlash | Esc - chiqish', True, WHITE)
        screen.blit(sub, (WIDTH//2 - sub.get_width()//2, HEIGHT//2 + wtext.get_height()))
    pygame.display.flip()
pygame.quit()
sys.exit()
