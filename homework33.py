import pygame
import random

pygame.init()

 
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Switch")


clock = pygame.time.Clock()
def random_color():
    return (random.randint(0,255), random.randint(0,255), random.randint(0,255))

# Sprite class
class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((100, 100))
        self.color = random_color()
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=(x, y))

    def change_color(self):
        self.color = random_color()
        self.image.fill(self.color)


sprite1 = ColorSprite(200, 200)
sprite2 = ColorSprite(400, 200)

all_sprites = pygame.sprite.Group(sprite1, sprite2)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                # Change colors randomly when S is pressed
                sprite1.change_color()
                sprite2.change_color()

    screen.fill((30, 30, 30))

    all_sprites.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()