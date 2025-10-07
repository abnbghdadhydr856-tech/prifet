# snake_arabic_final.py
import pygame
import sys
import random
import os
import arabic_reshaper
from bidi.algorithm import get_display

# ========== إعدادات أساسية ==========
pygame.init()
WIDTH, HEIGHT = 800, 500
GRID  = 25
COLS  = WIDTH  // GRID
ROWS  = HEIGHT // GRID
FPS   = 18

# ألوان
BACK        = (30, 33, 41)
SNAKE_COLOR = (255, 209, 61)
APPLE_COLOR = (224, 61, 90)
WHITE       = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("لعبة الثعبان – حيدر قصي")
clock  = pygame.time.Clock()

# ========== دالة تجهيز النص العربي ==========
def arabic(text):
    reshaped = arabic_reshaper.reshape(text)   # ربط الحروف
    return get_display(reshaped)               # ترتيب RTL

# ========== خطوط عربية ==========
FONT_BIG   = pygame.font.Font(r"C:\Windows\Fonts\tahoma.ttf", 56)
FONT_MID   = pygame.font.Font(r"C:\Windows\Fonts\tahoma.ttf", 36)
FONT_SMALL = pygame.font.Font(r"C:\Windows\Fonts\tahoma.ttf", 24)

# ========== دالة كتابة نص ==========
def draw_text(surface, text, font, color, pos, center=False):
    txt = font.render(text, True, color)
    rect = txt.get_rect()
    if center: rect.center = pos
    else:      rect.topleft = pos
    surface.blit(txt, rect)

# ========== رسم الثعبان ==========
def draw_snake(surface, snake):
    for i, (x, y) in enumerate(snake):
        rect = pygame.Rect(x*GRID+1, y*GRID+1, GRID-2, GRID-2)
        pygame.draw.rect(surface, SNAKE_COLOR, rect, border_radius=6)
        if i == 0:  # الرأس
            txt = FONT_SMALL.render(arabic("حيدر"), True, (0,0,0))
            surface.blit(txt, txt.get_rect(center=rect.center))

# ========== رسم التفاحة ==========
def draw_apple(surface, pos):
    rect = pygame.Rect(pos[0]*GRID, pos[1]*GRID, GRID, GRID)
    pygame.draw.rect(surface, APPLE_COLOR, rect, border_radius=8)

# ========== شاشة البداية ==========
def start_screen():
    while True:
        screen.fill(BACK)
        draw_text(screen, arabic("لعبة الثعبان – حيدر قصي"), FONT_BIG, SNAKE_COLOR,
                  (WIDTH//2, HEIGHT//2 - 60), center=True)
        draw_text(screen, arabic("اضغط SPACE للبدأ أو ESC للخروج"), FONT_MID, WHITE,
                  (WIDTH//2, HEIGHT//2 + 20), center=True)
        pygame.display.flip()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_SPACE:
                    return True
                if ev.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

# ========== شاشة Game Over ==========
def game_over_screen(score):
    while True:
        screen.fill(BACK)
        draw_text(screen, arabic("انتهت اللعبة!"), FONT_BIG, (224,61,90),
                  (WIDTH//2, HEIGHT//2 - 60), center=True)
        draw_text(screen, arabic(f"النقاط: {score}"), FONT_MID, WHITE,
                  (WIDTH//2, HEIGHT//2 + 10), center=True)
        draw_text(screen, arabic("SPACE = إعادة  |  ESC = خروج"), FONT_MID, WHITE,
                  (WIDTH//2, HEIGHT//2 + 60), center=True)
        pygame.display.flip()
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_SPACE:
                    return True
                if ev.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

# ========== الحلقة الرئيسية ==========
def main():
    snake = [(COLS//2, ROWS//2)]
    dx, dy = 1, 0
    apple = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
    score = 0
    while True:
        # معالجة الأحداث
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key in (pygame.K_UP, pygame.K_w) and dy == 0:
                    dx, dy = 0, -1
                if ev.key in (pygame.K_DOWN, pygame.K_s) and dy == 0:
                    dx, dy = 0, 1
                if ev.key in (pygame.K_LEFT, pygame.K_a) and dx == 0:
                    dx, dy = -1, 0
                if ev.key in (pygame.K_RIGHT, pygame.K_d) and dx == 0:
                    dx, dy = 1, 0
                if ev.key == pygame.K_ESCAPE:
                    return False

        # تحريك الرأس
        head_x, head_y = snake[0]
        new_head = ((head_x + dx) % COLS, (head_y + dy) % ROWS)
        if new_head in snake:           # اصطدام
            return score
        snake.insert(0, new_head)

        # أكل التفاحة
        if new_head == apple:
            score += 1
            while True:
                apple = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
                if apple not in snake: break
        else:
            snake.pop()

        # رسم
        screen.fill(BACK)
        draw_snake(screen, snake)
        draw_apple(screen, apple)
        draw_text(screen, arabic(f"النقاط: {score}"), FONT_MID, WHITE, (10, 10))
        pygame.display.flip()
        clock.tick(FPS)

# ========== التكرار العام ==========
while True:
    if not start_screen(): break
    result = main()
    if result is False: break
    if not game_over_screen(result): break

pygame.quit()
sys.exit()
