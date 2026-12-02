import math
import random
import pygame

# Screen dimensions and fps are hardcoded initially
##########################
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
FPS = 60
##########################

# Pygame setup
##########################
pygame.init()
font = pygame.font.Font(None, 28)  # Built-in font, loads faster than SysFont
small_font = pygame.font.Font(None, 22)  # Smaller font for the controls bar
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Basic wave sim")
clock = pygame.time.Clock()  # Keeps the sim at a steady FPS
##########################


# Colours
##########################
BACKGROUND = "#FFCFB5"  # Dark navy so the blue balls stand out
WHITE = (255, 255, 255)  # HUD text and aim line
GREY = (150, 150, 160)  # Controls bar text
##########################


class WaveNode:
    def __init__(self, y_position, x_position, radius, y_velocity):
        self.y_position = y_position
        self.x_position = x_position

        self.radius = radius

        self.y_velocity = y_velocity

    def draw(self, screen):  # Gives pygame the location and size of each node
        pygame.draw.circle(
            screen, "#E586FF", (self.x_position, self.y_position), self.radius
        )


NUM_NODES = 10
spacing = SCREEN_WIDTH / (NUM_NODES + 1)

nodes = []
for i in range(NUM_NODES):
    x = spacing * (i + 1)
    nodes.append(WaveNode(SCREEN_HEIGHT / 2, x, 5, 0))


# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw
    screen.fill(BACKGROUND)

    # Line connecting each node to the next
    points = [(node.x_position, node.y_position) for node in nodes]
    pygame.draw.lines(screen, "#E586FF", False, points, 2)

    for node in nodes:
        node.draw(screen)

    pygame.draw.rect(
        screen, ("#000000"), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 1)  # Screen border

    # FPS counter (top right)
    fps_text = font.render(f"FPS: {clock.get_fps():.0f}", True, (60, 60, 80))
    fps_rect = fps_text.get_rect(topright=(SCREEN_WIDTH - 10, 10))
    screen.blit(fps_text, fps_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
