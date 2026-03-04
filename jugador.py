import pygame

ANCHO, ALTO = 800, 600

class Jugador:
    def __init__(self, x, y):
        self.imagen = pygame.image.load("player.png").convert_alpha()
        self.imagen = pygame.transform.scale(self.imagen, (64, 64))
        self.nave = self.imagen.get_rect(topleft=(x, y))
        self.velocidad = 4

    def mover(self, teclas):
        if teclas[pygame.K_LEFT] and self.nave.left > 0:
            self.nave.x -= self.velocidad
        if teclas[pygame.K_RIGHT] and self.nave.right < ANCHO:
            self.nave.x += self.velocidad
        if teclas[pygame.K_UP] and self.nave.top > 0:
            self.nave.y -= self.velocidad
        if teclas[pygame.K_DOWN] and self.nave.bottom < ALTO:
            self.nave.y += self.velocidad

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, self.nave)

    @property
    def x(self):
        return self.x
    
    @property.setter
    def x(self,x):
        if x < 0 or x > 800:
            raise ValueError("Coordenada inválida")
        self.x = x
