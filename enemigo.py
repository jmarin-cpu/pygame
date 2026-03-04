import pygame
import random

ANCHO, ALTO = 600, 800
# Colores
BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)
ROJO = (255, 0, 0)

class Enemigo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()  # Muy importante
        self.image = pygame.image.load("enemigo2.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (64, 64))

        x = random.randint(0, ANCHO - self.image.get_width())
        y = -self.image.get_height()

        self.rect = self.image.get_rect(topleft=(x, y))
        self.velocidad=1

    def update(self):
        self.rect.y += self.velocidad
        # Rebote en los bordes
        if self.rect.top >= ANCHO or self.rect.bottom <= 0:
           # self.velocidad *= -1
           self.kill()

    def dibujar(self, pantalla):
        pantalla.blit(self.image, self.rect)