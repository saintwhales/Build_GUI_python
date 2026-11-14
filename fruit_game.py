import pygame
from pygame.locals import *
import random
import time, os

pygame.init()

screen_width = 600
screen_height = 400

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Fruit Spawn Game")

clock = pygame.time.Clock()


bg = pygame.image.load(os.path.join("fruit game/assets", "bg.jpeg"))
apple = pygame.image.load(os.path.join("fruit game/assets", "apple.png"))
banana = pygame.image.load(os.path.join("fruit game/assets", "banana.png"))
orange = pygame.image.load(os.path.join("fruit game/assets", "orange.png"))
basket = pygame.image.load(os.path.join("fruit game/assets", "basket.png"))

basket = pygame.transform.scale(basket, (100, 700))

apple = pygame.transform.scale(apple, (40, 40))
banana = pygame.transform.scale(banana, (40, 40))
orange = pygame.transform.scale(orange, (40, 40))

pygame.mixer.music.load(os.path.join("fruit game/assets", "jazz.mp3"))
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

basket_x = 250
basket_y = 320

apple_x = random.randint(0, 560)
apple_y = 0
banana_x = random.randint(0, 560)
banana_y = 0
orange_x = random.randint(0, 560)
orange_y = 0

increase = 4
score = 0
font = pygame.font.SysFont("Times New Roman", 28)
small_font = pygame.font.SysFont("Times New Roman", 20)
start_time = pygame.time.get_ticks()
running = True

while running:
    screen.blit(bg, (0, 0))
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

        if event.type == MOUSEMOTION:
            basket_x = event.pos[0] - basket.get_width() // 2

    if basket_x < 0:
        basket_x = 0
    if basket_x > 600 - basket.get_width():
        basket_x = 600 - basket.get_width()
    screen.blit(basket, (basket_x, basket_y))
    screen.blit(apple, (apple_x, apple_y))
    screen.blit(banana, (banana_x, banana_y))
    screen.blit(orange, (orange_x, orange_y))
    score_text = font.render("Points: " + str(score), True, (0, 0, 0))

    screen.blit(score_text, (20, 20))

    basket_rect = pygame.Rect(
        basket_x, basket_y, basket.get_width(), basket.get_height()
    )

    apple_rect = pygame.Rect(apple_x, apple_y, apple.get_width(), apple.get_height())

    banana_rect = pygame.Rect(
        banana_x, banana_y, banana.get_width(), banana.get_height()
    )

    orange_rect = pygame.Rect(
        orange_x, orange_y, orange.get_width(), orange.get_height()
    )

    # Moving fruits down
    apple_y += increase
    banana_y += increase
    orange_y += increase

    # catch apple
    if basket_rect.colliderect(apple_rect):
        score += 1
        print("Apple caught! + 1 point")
        apple_x = random.randint(0, 560)
        apple_y = -40

    # catch banana
    if basket_rect.colliderect(banana_rect):
        score += 2
        print("Banana caught! + 2 point")
        banana_x = random.randint(0, 560)
        banana_y = -40

    # catch orange
    if basket_rect.colliderect(orange_rect):
        score += 3
        print("Orange caught! + 3 point")
        orange_x = random.randint(0, 560)
        orange_y = -40

    # reset apple
    if apple_y > 400:
        apple_x = random.randint(0, 560)
        apple_y = -40
        increase += 0.2

    # reset banana
    if banana_y > 400:
        banana_x = random.randint(0, 560)
        banana_y = -40
        increase += 0.2

    # reset orange
    if orange_y > 400:
        orange_x = random.randint(0, 560)
        orange_y = -40
        increase += 0.2

    if score > 15:
        print("Game Over!")
        print(str(score) + "Fruit Points Collectd!")

        running = False

    pygame.display.update()
    clock.tick(60)

end_time = pygame.time.get_ticks()
time_taken = (end_time - start_time) / 1000
print("Time Taken: ", time_taken)
pygame.mixer.music.stop()
pygame.quit()
