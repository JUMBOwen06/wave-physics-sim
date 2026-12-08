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
GREY = (80, 80, 90)  # Controls bar text, dark enough to read on the peach background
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


NUM_NODES = 50  # Starting count; + and - to change
TENSION = 0.20  # How hard each node is pulled toward its neighbours (must stay under 1 or it blows up). Up/Down to change
DAMPING = 0.010  # Fraction of velocity lost each frame so waves die out. Left/Right to change
DRIVE_AMPLITUDE = 40  # How far the driven left end moves up and down, in pixels
drive_on = False  # D toggles the left end wiggling
drive_speed = 0.05  # Radians per frame; [ and ] to change
drive_phase = 0.0
right_end_free = False  # F toggles: a fixed end flips waves upside down when they bounce, a free end doesn't
REST_Y = SCREEN_HEIGHT / 2
spacing = SCREEN_WIDTH / (NUM_NODES + 1)

def make_nodes():  # A flat string at rest, spread evenly across the screen
    global spacing
    spacing = SCREEN_WIDTH / (NUM_NODES + 1)
    return [WaveNode(REST_Y, spacing * (i + 1), 5, 0) for i in range(NUM_NODES)]


nodes = make_nodes()


def left_end_y():  # The left end follows a sine wave when the driver is on, otherwise sits on the rest line
    return REST_Y + DRIVE_AMPLITUDE * math.sin(drive_phase) if drive_on else REST_Y


def right_end_y():  # A free end slides up and down with the last node, a fixed end stays on the rest line
    return nodes[-1].y_position if right_end_free else REST_Y


def update_physics():  # Pulls each node toward its neighbours
    heights = [left_end_y()] + [node.y_position for node in nodes] + [right_end_y()]
    for i, node in enumerate(nodes):
        pull = heights[i] + heights[i + 2] - 2 * heights[i + 1]
        node.y_velocity += TENSION * pull - DAMPING * node.y_velocity
    for node in nodes:
        node.y_position += node.y_velocity


def pluck(x0, y0, x1, y1):  # Holds every node between the last and current mouse position on a straight line, so fast drags don't skip nodes
    def nearest(x):
        return min(max(round(x / spacing) - 1, 0), NUM_NODES - 1)

    i0, i1 = nearest(x0), nearest(x1)
    for i in range(min(i0, i1), max(i0, i1) + 1):
        t = 1 if i0 == i1 else (i - i0) / (i1 - i0)
        nodes[i].y_position = y0 + (y1 - y0) * t
        nodes[i].y_velocity = 0


def draw_hud():  # Draws the stats in the top left and the controls along the bottom
    lines = [
        f"FPS: {clock.get_fps():.0f}",
        f"Nodes: {NUM_NODES}",
        f"Tension: {TENSION:.2f}",
        f"Damping: {DAMPING:.3f}",
        f"Driver: {f'{drive_speed:.3f} rad/frame' if drive_on else 'off'}",
        f"Right end: {'free' if right_end_free else 'fixed'}",
    ]
    if paused:
        lines.append("PAUSED")
    for n, line in enumerate(lines):
        screen.blit(font.render(line, True, "#000000"), (10, 10 + n * 24))

    controls = "Drag: pluck   Space: pause   R: reset   Up/Down: tension   Left/Right: damping   D: driver   [ / ]: driver speed   + / -: nodes   F: free end"
    text = small_font.render(controls, True, GREY)
    screen.blit(text, text.get_rect(midbottom=(SCREEN_WIDTH / 2, SCREEN_HEIGHT - 10)))


paused = False
last_mouse = None  # Where the mouse was last frame while dragging
pygame.key.set_repeat(300, 50)  # Holding a tuning key keeps changing the value

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:
                nodes = make_nodes()
                drive_phase = 0.0
            elif event.key == pygame.K_UP:
                TENSION = min(TENSION + 0.01, 0.9)
            elif event.key == pygame.K_DOWN:
                TENSION = max(TENSION - 0.01, 0.01)
            elif event.key == pygame.K_RIGHT:
                DAMPING = min(DAMPING + 0.001, 0.1)
            elif event.key == pygame.K_LEFT:
                DAMPING = max(DAMPING - 0.001, 0.0)
            elif event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS, pygame.K_MINUS, pygame.K_KP_MINUS):
                step = -1 if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) else 1
                NUM_NODES = min(max(NUM_NODES + step, 2), 300)
                nodes = make_nodes()  # shortcut: rebuilding flattens the string; interpolate the old shape if that gets annoying
            elif event.key == pygame.K_f:
                right_end_free = not right_end_free
            elif event.key == pygame.K_d:
                drive_on = not drive_on
                drive_phase = 0.0  # Start each drive from the rest line so the end doesn't jump
            elif event.key == pygame.K_RIGHTBRACKET:
                drive_speed = min(drive_speed * 1.1, 1.0)
            elif event.key == pygame.K_LEFTBRACKET:
                drive_speed = max(drive_speed / 1.1, 0.002)

    # Update
    if not paused:
        drive_phase += drive_speed
        update_physics()
    if pygame.mouse.get_pressed()[0]:  # Hold left click to drag the string
        mouse = pygame.mouse.get_pos()
        pluck(*(last_mouse or mouse), *mouse)
        last_mouse = mouse
    else:
        last_mouse = None

    # Draw
    screen.fill(BACKGROUND)

    # Line connecting each node to the next, tied to both walls
    points = [(0, left_end_y())] + [(node.x_position, node.y_position) for node in nodes] + [(SCREEN_WIDTH, right_end_y())]
    pygame.draw.lines(screen, "#E586FF", False, points, 2)

    for node in nodes:
        node.draw(screen)

    # Border
    pygame.draw.rect(screen, ("#000000"), (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 1)

    draw_hud()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
