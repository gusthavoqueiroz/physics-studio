import pygame
import math

# Initialize Pygame
pygame.init()

# Set the dimensions of the window
LARGURA = 450
ALTURA = 800

# Set the physics and simulation parameters
FPS = 60
GRAVIDADE = 500
RESTITUICAO = 0.8

# Set the center of the circular barrier
CENTRO_X = LARGURA // 2
CENTRO_Y = ALTURA // 2

# Set the radius and color of the barrier
RAIO_BARREIRA = 190
COR_BARREIRA = (255, 255, 255)

# Create the window and return the surface object
tela = pygame.display.set_mode((LARGURA, ALTURA))

# Create a clock object to control the frame rate
relogio = pygame.time.Clock()

# Set the title of the window
pygame.display.set_caption("Physics Studio")

# Control the main simulation loop
executando = True

# Set the initial position of the ball
bola_x = LARGURA // 2
bola_y = ALTURA // 2

# Set the initial velocity of the ball in pixels per second
velocidade_x = 100
velocidade_y = 0

# Set the radius of the ball
raio = 20

# Set the color of the ball
cor_bola = (255, 0, 200)  # Magenta

# Main simulation loop
while executando:

    # Calculate the time elapsed since the last frame in seconds
    dt = relogio.tick(FPS) / 1000

    # Process all pending events
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Apply gravity to the vertical velocity
    velocidade_y += GRAVIDADE * dt

    # Update the position of the ball based on its velocity and delta time
    bola_x += velocidade_x * dt
    bola_y += velocidade_y * dt

    # Calculate the displacement between the barrier center and the ball center
    dx = bola_x - CENTRO_X
    dy = bola_y - CENTRO_Y

    # Calculate the Euclidean distance between both centers
    distancia = math.hypot(dx, dy)

    # Calculate the maximum allowed distance from the barrier center
    distancia_maxima = RAIO_BARREIRA - raio

    # Check for collision with the circular barrier
    if distancia >= distancia_maxima:

        # Normalize the displacement vector to obtain the unit normal vector
        normal_x = dx / distancia
        normal_y = dy / distancia

        # Correct the ball position to prevent it from crossing the barrier
        bola_x = CENTRO_X + normal_x * distancia_maxima
        bola_y = CENTRO_Y + normal_y * distancia_maxima

        # Calculate the dot product between the velocity and normal vectors
        produto_escalar = (
            velocidade_x * normal_x
            + velocidade_y * normal_y
        )

        # Reflect the velocity only if the ball is moving outward
        if produto_escalar > 0:

            # Reflect the horizontal velocity component
            velocidade_x -= (
                (1 + RESTITUICAO)
                * produto_escalar
                * normal_x
            )

            # Reflect the vertical velocity component
            velocidade_y -= (
                (1 + RESTITUICAO)
                * produto_escalar
                * normal_y
            )

    # Clear the window with a black background
    tela.fill((0, 0, 0))

    # Draw the circular barrier
    pygame.draw.circle(
        tela,
        COR_BARREIRA,
        (CENTRO_X, CENTRO_Y),
        RAIO_BARREIRA,
        3
    )

    # Draw the ball
    pygame.draw.circle(
        tela,
        cor_bola,
        (int(bola_x), int(bola_y)),
        raio
    )

    # Update the display
    pygame.display.flip()

# Uninitialize all Pygame modules
pygame.quit()