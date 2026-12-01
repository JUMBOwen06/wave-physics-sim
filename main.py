import math
import random
import pygame

# Screen dimensions and fps are hardcoded initially, but can be changed
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
FPS = 60

# Easy settings to change
##########################
# Kinematic
WAVE_SPEED = 0
WAVE_FREQUENCY = 0  
WAVE_LENGTH = 0

AMPLITUDE = 0
##########################

WAVE_SPEED = WAVE_LENGTH * WAVE_FREQUENCY
# Linear


# Pygame setup
##########################
pygame.init()
font = pygame.font.Font(None, 28)                                   # Built-in font, loads faster than SysFont
small_font = pygame.font.Font(None, 22)                             # Smaller font for the controls bar
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Basic wave sim")
clock = pygame.time.Clock()                                         # Keeps the sim at a steady FPS
##########################


# Colours
##########################
BACKGROUND = ("#FFCFB5")           # Dark navy so the blue balls stand out
WHITE = (255, 255, 255)             # HUD text and aim line
GREY = (150, 150, 160)              # Controls bar text
##########################
class WaveNode:
    def __init__(self, y_position, x_position, radius, y_velocity):
        self.y_position = y_position
        self.x_position = x_position

        self.radius = radius

        self.y_velocity = y_velocity

    def draw(self, screen): # Gives pygame the location and size of each ball
    pygame.draw.circle(
        screen,
        (self.x_position, self.y_position),
        self.radius
    )

node1 = WaveNode()

nodes = [node1]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw
    screen.fill(BACKGROUND)

    for node in nodes:
        node.draw(screen)

    pygame.draw.rect(screen, ("#FFFFFF"), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 2)    # Screen border

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()