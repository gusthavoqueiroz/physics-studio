import pygame

# Initialize Pygame
pygame.init()

# Set the dimensions of the window
LARGURA = 450
ALTURA = 800
FPS = 60  

# Create the window and return the surface object
tela = pygame.display.set_mode((LARGURA, ALTURA))

# Create a clock object to control the frame rate
relogio = pygame.time.Clock()

# Set the title of the window
pygame.display.set_caption("Physics Studio")


executando = True

bola_x = LARGURA // 2
bola_y = ALTURA // 2

raio = 20

cor_bola = (255, 0, 200)  # Magenta

# Game Loop
while executando:
    # Return a list of all events that have occurred since the last time this function was called
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Fill the window with a color (RGB)
    tela.fill((0, 0, 0))  # Black background

    pygame.draw.circle(
        tela, 
        cor_bola, 
        (bola_x, bola_y), 
        raio
    )

    # Update the display
    pygame.display.flip()

    relogio.tick(FPS)  # Limit the frame rate to FPS

pygame.quit()
