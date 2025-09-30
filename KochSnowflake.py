import pygame, math

# --- configuración ---
width, height = 800, 800
white, black, blue = (255,255,255), (0,0,0), (0,150,255)

pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Copo de nieve de Koch")
clock = pygame.time.Clock()

# --- función recursiva para dibujar una línea con Koch ---
def koch_line(screen, p1, p2, depth):
    if depth == 0:
        pygame.draw.line(screen, white, p1, p2, 1)
    else:
        x1, y1 = p1
        x5, y5 = p2
        dx = (x5 - x1) / 3
        dy = (y5 - y1) / 3

        # puntos de división
        x2, y2 = x1 + dx, y1 + dy
        x3, y3 = x1 + 2*dx, y1 + 2*dy

        # punto del "pico" (rotación 60°)
        angle = math.pi/3
        x_mid = (x1 + x5) / 2
        y_mid = (y1 + y5) / 2
        x4 = x2 + math.cos(angle) * (x3 - x2) - math.sin(angle) * (y3 - y2)
        y4 = y2 + math.sin(angle) * (x3 - x2) + math.cos(angle) * (y3 - y2)

        # recursión
        koch_line(screen, (x1,y1), (x2,y2), depth-1)
        koch_line(screen, (x2,y2), (x4,y4), depth-1)
        koch_line(screen, (x4,y4), (x3,y3), depth-1)
        koch_line(screen, (x3,y3), (x5,y5), depth-1)

# --- bucle principal ---
def main():
    depth = 0   # nivel inicial
    max_depth = 7

    while True:
        clock.tick(10)  # baja velocidad para ver cambios
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill(black)

        # triángulo inicial
        size = 400
        h = size * math.sqrt(3) / 2
        p1 = (width//2 - size//2, height//2 + h/2)
        p2 = (width//2 + size//2, height//2 + h/2)
        p3 = (width//2, height//2 - h/2)

        koch_line(screen, p1, p2, depth)
        koch_line(screen, p2, p3, depth)
        koch_line(screen, p3, p1, depth)

        pygame.display.update()

        # animación: aumentar la profundidad poco a poco
        depth = (depth + 1) % (max_depth+1)

if __name__ == "__main__":
    main()
