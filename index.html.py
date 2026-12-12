
import pygame
import random
import sys
import math

pygame.init()

# Розміри вікна
WIDTH = 1200
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Інтерактивна Сонячна система")

clock = pygame.time.Clock()

# Кольори
BLACK = (5, 8, 25)
WHITE = (255, 255, 255)
GRAY = (100, 110, 130)

PANEL_COLOR = (20, 30, 55)
BUTTON_COLOR = (40, 65, 100)
BUTTON_HOVER = (65, 100, 150)

# Шрифти
title_font = pygame.font.SysFont("arial", 42, bold=True)
font = pygame.font.SysFont("arial", 16)
small_font = pygame.font.SysFont("arial", 14)

# Керування швидкістю
speed_multiplier = 1.0

MIN_SPEED = 0.0
MAX_SPEED = 5.0
SPEED_STEP = 0.25

# Створення зірок
stars = []

for i in range(250):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 2),
        random.randint(120, 255)
    ])

# Сонце
SUN_X = WIDTH // 2
SUN_Y = HEIGHT // 2
SUN_RADIUS = 42

# Дані планет
planets = [
    {
        "name": "Меркурій",
        "orbit": 75,
        "radius": 7,
        "color": (160, 155, 145),
        "speed": 1.60
    },
    {
        "name": "Венера",
        "orbit": 115,
        "radius": 12,
        "color": (230, 180, 100),
        "speed": 1.20
    },
    {
        "name": "Земля",
        "orbit": 155,
        "radius": 13,
        "color": (40, 120, 240),
        "speed": 1.00
    },
    {
        "name": "Марс",
        "orbit": 195,
        "radius": 10,
        "color": (210, 80, 50),
        "speed": 0.80
    },
    {
        "name": "Юпітер",
        "orbit": 240,
        "radius": 25,
        "color": (210, 170, 130),
        "speed": 0.45
    },
    {
        "name": "Сатурн",
        "orbit": 290,
        "radius": 21,
        "color": (220, 195, 140),
        "speed": 0.32
    },
    {
        "name": "Уран",
        "orbit": 340,
        "radius": 16,
        "color": (120, 210, 220),
        "speed": 0.23
    },
    {
        "name": "Нептун",
        "orbit": 385,
        "radius": 15,
        "color": (50, 90, 220),
        "speed": 0.17
    }
]

# Початкові кути планет
for planet in planets:
    planet["angle"] = random.uniform(0, 2 * math.pi)

# Місяць
moon_angle = 0
moon_speed = 1.5
moon_orbit = 24
moon_radius = 4


# Функція затемнення планети
def draw_shadow(x, y, radius, color):

    dx = SUN_X - x
    dy = SUN_Y - y

    distance = math.hypot(dx, dy)

    if distance == 0:
        return

    dx /= distance
    dy /= distance

    pygame.draw.circle(
        screen,
        color,
        (int(x), int(y)),
        radius
    )

    shadow_surface = pygame.Surface(
        (radius * 2 + 4, radius * 2 + 4),
        pygame.SRCALPHA
    )

    shadow_x = radius + 2 - dx * radius * 0.65
    shadow_y = radius + 2 - dy * radius * 0.65

    pygame.draw.circle(
        shadow_surface,
        (5, 8, 25, 220),
        (int(shadow_x), int(shadow_y)),
        radius
    )

    mask = pygame.Surface(
        (radius * 2 + 4, radius * 2 + 4),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        mask,
        (255, 255, 255, 255),
        (radius + 2, radius + 2),
        radius
    )

    shadow_surface.blit(
        mask,
        (0, 0),
        special_flags=pygame.BLEND_RGBA_MULT
    )

    screen.blit(
        shadow_surface,
        (int(x - radius - 2), int(y - radius - 2))
    )

    pygame.draw.circle(
        screen,
        (80, 85, 110),
        (int(x), int(y)),
        radius,
        1
    )


# Малювання Сонця
def draw_sun():

    pygame.draw.circle(
        screen,
        (100, 65, 20),
        (SUN_X, SUN_Y),
        60
    )

    pygame.draw.circle(
        screen,
        (180, 105, 25),
        (SUN_X, SUN_Y),
        50
    )

    pygame.draw.circle(
        screen,
        (255, 190, 40),
        (SUN_X, SUN_Y),
        SUN_RADIUS
    )

    pygame.draw.circle(
        screen,
        (255, 230, 100),
        (SUN_X - 10, SUN_Y - 10),
        18
    )


# Малювання планет
def draw_planet(planet, x, y):

    radius = planet["radius"]

    if planet["name"] == "Сатурн":

        pygame.draw.ellipse(
            screen,
            (150, 125, 90),
            (int(x - 34), int(y - 10), 68, 20),
            4
        )

    draw_shadow(
        x,
        y,
        radius,
        planet["color"]
    )

    if planet["name"] == "Сатурн":

        pygame.draw.ellipse(
            screen,
            (180, 155, 110),
            (int(x - 34), int(y - 10), 68, 20),
            2
        )

    name = font.render(
        planet["name"],
        True,
        WHITE
    )

    screen.blit(
        name,
        (int(x - name.get_width() // 2), int(y + radius + 5))
    )


# Малювання Землі та Місяця
def draw_earth_moon(x, y):

    radius = 13

    dx = SUN_X - x
    dy = SUN_Y - y

    distance = math.hypot(dx, dy)

    if distance > 0:
        dx /= distance
        dy /= distance

    pygame.draw.circle(
        screen,
        (30, 100, 220),
        (int(x), int(y)),
        radius
    )

    # Континенти
    pygame.draw.ellipse(
        screen,
        (50, 190, 90),
        (int(x - 9), int(y - 7), 12, 9)
    )

    pygame.draw.ellipse(
        screen,
        (50, 190, 90),
        (int(x + 1), int(y + 2), 8, 7)
    )

    # Тінь Землі
    shadow_surface = pygame.Surface(
        (radius * 2 + 4, radius * 2 + 4),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        shadow_surface,
        (5, 8, 25, 225),
        (
            int(radius + 2 - dx * radius * 0.65),
            int(radius + 2 - dy * radius * 0.65)
        ),
        radius
    )

    mask = pygame.Surface(
        (radius * 2 + 4, radius * 2 + 4),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        mask,
        (255, 255, 255, 255),
        (radius + 2, radius + 2),
        radius
    )

    shadow_surface.blit(
        mask,
        (0, 0),
        special_flags=pygame.BLEND_RGBA_MULT
    )

    screen.blit(
        shadow_surface,
        (int(x - radius - 2), int(y - radius - 2))
    )

    pygame.draw.circle(
        screen,
        (100, 150, 230),
        (int(x), int(y)),
        radius,
        1
    )

    # Орбіта Місяця
    pygame.draw.circle(
        screen,
        (90, 100, 120),
        (int(x), int(y)),
        moon_orbit,
        1
    )

    # Координати Місяця
    moon_x = x + math.cos(moon_angle) * moon_orbit
    moon_y = y + math.sin(moon_angle) * moon_orbit

    draw_shadow(
        moon_x,
        moon_y,
        moon_radius,
        (200, 200, 210)
    )

    # Назва Землі
    name = font.render(
        "Земля",
        True,
        WHITE
    )

    screen.blit(
        name,
        (int(x - 20), int(y + 18))
    )


# Панель керування швидкістю
def draw_controls():

    panel = pygame.Rect(20, HEIGHT - 115, 350, 95)

    pygame.draw.rect(
        screen,
        PANEL_COLOR,
        panel,
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        (80, 110, 150),
        panel,
        2,
        border_radius=12
    )

    title = font.render(
        "КЕРУВАННЯ ШВИДКІСТЮ",
        True,
        WHITE
    )

    screen.blit(title, (35, HEIGHT - 105))

    buttons = [
        (35, HEIGHT - 65, 45, 35, "-"),
        (95, HEIGHT - 65, 45, 35, "+"),
        (155, HEIGHT - 65, 65, 35, "||"),
        (235, HEIGHT - 65, 100, 35, "RESET")
    ]

    mouse_pos = pygame.mouse.get_pos()

    for x, y, w, h, text in buttons:

        rect = pygame.Rect(x, y, w, h)

        color = (
            BUTTON_HOVER
            if rect.collidepoint(mouse_pos)
            else BUTTON_COLOR
        )

        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=7
        )

        button_text = font.render(
            text,
            True,
            WHITE
        )

        screen.blit(
            button_text,
            (
                rect.centerx - button_text.get_width() // 2,
                rect.centery - button_text.get_height() // 2
            )
        )

    speed_text = font.render(
        f"Швидкість: {speed_multiplier:.2f}x",
        True,
        (120, 220, 255)
    )

    screen.blit(
        speed_text,
        (390, HEIGHT - 75)
    )

    # Стан системи
    if speed_multiplier == 0:
        status = "ПАУЗА"
    else:
        status = "РУХ"

    status_text = small_font.render(
        status,
        True,
        (255, 200, 100)
    )

    screen.blit(
        status_text,
        (390, HEIGHT - 50)
    )


# Головний цикл
running = True

while running:

    dt = clock.tick(60) / 1000

    # Події
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Керування клавіатурою
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RIGHT:
                speed_multiplier = min(
                    MAX_SPEED,
                    speed_multiplier + SPEED_STEP
                )

            if event.key == pygame.K_LEFT:
                speed_multiplier = max(
                    MIN_SPEED,
                    speed_multiplier - SPEED_STEP
                )

            if event.key == pygame.K_SPACE:

                if speed_multiplier > 0:
                    speed_multiplier = 0
                else:
                    speed_multiplier = 1.0

            if event.key == pygame.K_r:
                speed_multiplier = 1.0

        # Керування мишкою
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mx, my = event.pos

                if pygame.Rect(
                    35, HEIGHT - 65, 45, 35
                ).collidepoint(mx, my):

                    speed_multiplier = max(
                        MIN_SPEED,
                        speed_multiplier - SPEED_STEP
                    )

                if pygame.Rect(
                    95, HEIGHT - 65, 45, 35
                ).collidepoint(mx, my):

                    speed_multiplier = min(
                        MAX_SPEED,
                        speed_multiplier + SPEED_STEP
                    )

                if pygame.Rect(
                    155, HEIGHT - 65, 65, 35
                ).collidepoint(mx, my):

                    if speed_multiplier > 0:
                        speed_multiplier = 0
                    else:
                        speed_multiplier = 1.0

                if pygame.Rect(
                    235, HEIGHT - 65, 100, 35
                ).collidepoint(mx, my):

                    speed_multiplier = 1.0

    # Очищення екрана
    screen.fill(BLACK)

    # Малювання зірок
    for star in stars:

        x, y, size, brightness = star

        pygame.draw.circle(
            screen,
            (brightness, brightness, brightness),
            (x, y),
            size
        )

    # Заголовок
    title = title_font.render(
        "СОНЯЧНА СИСТЕМА",
        True,
        WHITE
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 20)
    )

    # Орбіти планет
    for planet in planets:

        pygame.draw.circle(
            screen,
            GRAY,
            (SUN_X, SUN_Y),
            planet["orbit"],
            1
        )

    # Сонце
    draw_sun()

    sun_text = font.render(
        "СОНЦЕ",
        True,
        (255, 220, 100)
    )

    screen.blit(
        sun_text,
        (SUN_X - 25, SUN_Y + 48)
    )

    # Рух планет
    for planet in planets:

        planet["angle"] += (
            planet["speed"] * dt * speed_multiplier
        )

        x = SUN_X + math.cos(
            planet["angle"]
        ) * planet["orbit"]

        y = SUN_Y + math.sin(
            planet["angle"]
        ) * planet["orbit"]

        if planet["name"] == "Земля":

            draw_earth_moon(x, y)

        else:

            draw_planet(planet, x, y)

    # Рух Місяця
    moon_angle += moon_speed * dt * speed_multiplier

    # Панель керування
    draw_controls()

    pygame.display.flip()


pygame.quit()
sys.exit()
