import pygame, math
import os

os.environ["SDL_VIDEO_CENTERED"]='1'

pink, black, brown = (255, 192, 203), (0, 0, 0), (150, 75, 0) #Colores
width, height = 1100, 900 #Tamaño de la ventana

pygame.init()
pygame.display.set_caption("Fractal Tree")
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

def FractalTree(position, angle, z_value, n_value, direction,color=brown, depth=0):
    branch_ratio = 0.30
    branch = z_value * branch_ratio
    angle_x = branch * math.cos(direction)
    angle_y = branch * math.sin(direction)
    (x, y) = n_value
    next_position = (x + angle_x, y + angle_y)
    pygame.draw.line(screen, color, n_value, next_position)

    if position > 0:
        if depth == 0:
            color1 = pink
        else:
            color1 = color

        new = z_value * (1 - branch_ratio)
        FractalTree(position-1, angle, new, next_position, direction-angle, color1, depth+1)
        FractalTree(position-1, angle, new, next_position, direction+angle, color1, depth+1)


def main():
    #angle = 0
    while True:
        clock.tick(45)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        # tiempo en segundos desde que empezó pygame
        t = pygame.time.get_ticks() / 1000.0

        # parámetros de la oscilación (ajusta si quieres más/amplitud o más rápido)
        max_angle = 0.7       # amplitud en radianes (≈40°)
        freq = 0.05           # frecuencia en Hz (ciclos por segundo)

        # cálculo del ángulo oscilante (va de -max_angle a +max_angle)
        angle = math.sin(2 * math.pi * freq * t) * max_angle
        
        screen.fill(black)
        FractalTree(11, angle, height * 0.9, (width//2, height-50), -math.pi/2)
        pygame.display.update()

if __name__=='__main__':
    main()
    pygame.quit()

    #Position: Controla la profundidad (cuántos niveles)
    #z_value: Longitud del arból
    #branch_ratio: Tamaño de la rama hija
    #branch: Longitud que pasa a las llamadas recursivas (ramas que se derivan de la rama principal)