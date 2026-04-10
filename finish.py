import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("OHH NOO MY FRUITS")

clock = pygame.time.Clock()

GAME_DURATION = 60000

try:
    apple_img = pygame.image.load("apple.png")
    apple_img = pygame.transform.scale(apple_img, (45, 45))
except:
    apple_img = None

try:
    banana_img = pygame.image.load("banana.png")
    banana_img = pygame.transform.scale(banana_img, (50, 50))
except:
    banana_img = None

try:
    grape_img = pygame.image.load("grape.png")
    grape_img = pygame.transform.scale(grape_img, (55, 55))
except:
    grape_img = None

try:
    bomb_img = pygame.image.load("bomb.png")
    bomb_img = pygame.transform.scale(bomb_img, (40, 40))
except:
    bomb_img = None

try:
    keranjang_img = pygame.image.load("keranjang.png")
    keranjang_img = pygame.transform.scale(keranjang_img, (120, 80))
except:
    keranjang_img = None

try:
    bg_img = pygame.image.load("background.png")
    bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))
except:
    bg_img = None

class GameObject:
    def __init__(self, x, y, w, h, speed):
        self.rect = pygame.Rect(x, y, w, h)
        self.speed = speed

class Keranjang(GameObject):
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < WIDTH - self.rect.width:
            self.rect.x += self.speed

class Fruit(GameObject):
    def __init__(self, x, y, w, h, speed, jenis):
        super().__init__(x, y, w, h, speed)
        self.jenis = jenis

    def move(self):
        self.rect.y += self.speed

class Bomb(GameObject):
    def move(self):
        self.rect.y += self.speed

def reset_game():
    global keranjang, fruits, bombs, score, game_over, spawn_timer, start_time

    keranjang = Keranjang(250, 330, 100, 50, 7)
    fruits = []
    bombs = []
    score = 0
    game_over = False
    spawn_timer = 0
    start_time = pygame.time.get_ticks()

reset_game()

font = pygame.font.SysFont(None, 36)

while True:
    if bg_img:
        screen.blit(bg_img, (0, 0))
    else:
        screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    if not game_over:
        keys = pygame.key.get_pressed()
        keranjang.move(keys)

        current_time = pygame.time.get_ticks()
        remaining_time = max(0, (GAME_DURATION - (current_time - start_time)) // 1000)

        if remaining_time <= 0:
            game_over = True

        spawn_timer += 1
        if spawn_timer > 70:
            x = random.randint(0, WIDTH - 40)
            jenis = random.choice(["apple", "banana", "grape"])
            fruits.append(Fruit(x, 0, 30, 30, 3 + score // 5, jenis))
            spawn_timer = 0

        if random.randint(1, 100) < 3 and len(bombs) < 3:
            x = random.randint(0, WIDTH - 30)
            bombs.append(Bomb(x, 0, 30, 30, 5))

        for fruit in fruits:
            fruit.move()

        for bomb in bombs:
            bomb.move()

        for fruit in fruits[:]:
            if fruit.rect.colliderect(keranjang.rect):
                fruits.remove(fruit)
                score += 1
            elif fruit.rect.y > HEIGHT:
                fruits.remove(fruit)

        for bomb in bombs:
            if bomb.rect.colliderect(keranjang.rect):
                game_over = True

        fruits = [f for f in fruits if f.rect.y < HEIGHT]
        bombs = [b for b in bombs if b.rect.y < HEIGHT]

        if keranjang_img:
            screen.blit(keranjang_img, keranjang.rect)
        else:
            pygame.draw.rect(screen, (0, 255, 0), keranjang.rect)

        for fruit in fruits:
            if fruit.jenis == "apple" and apple_img:
                screen.blit(apple_img, fruit.rect)
            elif fruit.jenis == "banana" and banana_img:
                screen.blit(banana_img, fruit.rect)
            elif fruit.jenis == "grape" and grape_img:
                screen.blit(grape_img, fruit.rect)
            else:
                pygame.draw.rect(screen, (255, 0, 0), fruit.rect)

        for bomb in bombs:
            if bomb_img:
                screen.blit(bomb_img, bomb.rect)
            else:
                pygame.draw.rect(screen, (0, 0, 0), bomb.rect)

        score_text = font.render(f"Score: {score}", True, (0, 0, 0))
        time_text = font.render(f"Time: {remaining_time}", True, (0, 0, 0))

        screen.blit(score_text, (10, 10))
        screen.blit(time_text, (10, 40))

    else:
        over_text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Final Score: {score}", True, (0, 0, 0))
        restart_text = font.render("Press R to Restart", True, (0, 0, 0))

        screen.blit(over_text, (200, 140))
        screen.blit(score_text, (200, 180))
        screen.blit(restart_text, (170, 220))

    pygame.display.update()
    clock.tick(60)