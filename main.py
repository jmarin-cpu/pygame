import pygame
from jugador import Jugador
from enemigo import Enemigo

pygame.init()

pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Juego")

#Para salir del juego
ejecutando = True
#Para las teclas
velocidad = 1
x=350
y=500

#Texto
fuente = pygame.font.Font(None, 36)

jugador = Jugador(x, y)
jugador.x=300
#enemigos = Enemigo(300, 200)
enemigos = pygame.sprite.Group()

TIEMPO_ENEMIGO = 1000  # milisegundos (1 segundo)
ultimo_enemigo = 0

while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    tiempo_actual = pygame.time.get_ticks()

    if tiempo_actual - ultimo_enemigo > TIEMPO_ENEMIGO:
        enemigos.add(Enemigo(300, 200))
        ultimo_enemigo = tiempo_actual

    #Para ver que teclas se han presionado
    teclas = pygame.key.get_pressed()

    #Jugador Lee las teclas
    jugador.mover(teclas)

    # Movimiento enemigo
    enemigos.update()


    #***** Pintamos el fondo  ***********
    #pantalla.fill((0, 0, 0))
    fondo = pygame.image.load("fondo2.jpg")
    fondo = pygame.transform.scale(fondo, (800, 600)) #que ocupe toda la pantalla

    #***** Pintamos el texto  ************+
    texto = fuente.render(f"Puntos: 0", True, (255, 255, 255))

    #********** Pintamos la nave  *********
    jugador.dibujar(fondo)
    enemigos.draw(fondo)

    # Colisión
    for enemigo in enemigos:
        if jugador.nave.colliderect(enemigo.rect):
            print("¡Chocaste con un enemigo!")


    #********** POSICIONAR COSAS  ******************
    pantalla.blit(fondo, (0, 0)) #Posicionamos el fondo
    pantalla.blit(texto, (20, 20)) #Posicionamos el texto

    #pantalla.blit(imagen, (350, 500)) #posicionamos la imagen
    #pantalla.blit(imagen, (x, y)) #posicionamos la imagen


    pygame.display.update()

pygame.quit()
