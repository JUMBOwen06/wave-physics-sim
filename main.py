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


NUM_NODES = 50
TENSION = 0.01  # How hard each node is pulled toward its neighbours (must stay under 1 or it blows up)
DAMPING = 0.01  # Fraction of velocity lost each frame so waves die out
REST_Y = SCREEN_HEIGHT / 2
spacing = SCREEN_WIDTH / (NUM_NODES + 1)

nodes = []
for i in range(NUM_NODES):
    x = spacing * (i + 1)
    nodes.append(WaveNode(REST_Y, x, 5, 0))


def update_physics():  # Pulls each node toward its neighbours; the ends are tied to the rest line
    heights = [REST_Y] + [node.y_position for node in nodes] + [REST_Y]
    for i, node in enumerate(nodes):
        pull = heights[i] + heights[i + 2] - 2 * heights[i + 1]
        node.y_velocity += TENSION * pull - DAMPING * node.y_velocity
    for node in nodes:
        node.y_position += node.y_velocity


def pluck(mouse_x, mouse_y):  # Grabs the node nearest the mouse and holds it there
    i = min(max(round(mouse_x / spacing) - 1, 0), NUM_NODES - 1)
    nodes[i].y_position = mouse_y
    nodes[i].y_velocity = 0


def draw_hud():  # Draws the stats in the top left and the controls along the bottom
    lines = [f"FPS: {clock.get_fps():.0f}", f"Nodes: {NUM_NODES}"]
    if paused:
        lines.append("PAUSED")
    for n, line in enumerate(lines):
        screen.blit(font.render(line, True, "#000000"), (10, 10 + n * 24))


paused = False

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            paused = not paused

    # Update
    if not paused:
        update_physics()
    if pygame.mouse.get_pressed()[0]:  # Hold left click to drag the string
        pluck(*pygame.mouse.get_pos())

    # Draw
    screen.fill(BACKGROUND)

    # Line connecting each node to the next
    points = [(node.x_position, node.y_position) for node in nodes]
    pygame.draw.lines(screen, "#E586FF", False, points, 2)

    for node in nodes:
        node.draw(screen)

    # Border
    pygame.draw.rect(screen, ("#000000"), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 1)

    draw_hud()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
