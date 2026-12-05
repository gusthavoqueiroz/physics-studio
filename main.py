import pygame

# Initialize Pygame
pygame.init()

# Set the dimensions of the window
LARGURA = 450
ALTURA = 800

FPS = 60  
GRAVIDADE = 500
RESTITUICAO = 0.8

# Create the window and return the surface object
tela = pygame.display.set_mode((LARGURA, ALTURA))

# Create a clock object to control the frame rate
relogio = pygame.time.Clock()

# Set the title of the window
pygame.display.set_caption("Physics Studio")


executando = True

bola_x = LARGURA // 2
bola_y = ALTURA // 2

# Set the initial speed of the ball, pixels per second
velocidade_x = 100
velocidade_y = 0


raio = 20

cor_bola = (255, 0, 200)  # Magenta

# Game Loop
while executando:

    # Calculate the time elapsed since the last frame in seconds
    dt = relogio.tick(FPS) / 1000

    # Return a list of all events that have occurred since the last time this function was called
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Update the position of the ball based on its speed and the time elapsed
    velocidade_y += GRAVIDADE * dt
    bola_x += velocidade_x * dt
    bola_y += velocidade_y * dt

    # Check for collisions with the window boundaries and reverse the speed if necessary
    if bola_x + raio >= LARGURA:
        bola_x = LARGURA - raio
        velocidade_x = -velocidade_x * RESTITUICAO

    elif bola_x - raio <= 0:
        bola_x = raio
        velocidade_x = -velocidade_x * RESTITUICAO


    if bola_y + raio >= ALTURA:
        bola_y = ALTURA - raio
        velocidade_y = -velocidade_y * RESTITUICAO

    elif bola_y - raio <= 0:
        bola_y = raio
        velocidade_y = -velocidade_y * RESTITUICAO


    # Fill the window with a color (RGB)
    tela.fill((0, 0, 0))  # Black background

    pygame.draw.circle(
        tela, 
        cor_bola, 
        (int(bola_x), int(bola_y)), 
        raio
    )

    # Update the display
    pygame.display.flip()


pygame.quit()
