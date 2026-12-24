import math
import random
import sys
import pygame
from pygame.math import Vector2

pygame.init()

WIDTH, HEIGHT = 1000, 700
FPS = 60
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Arena - Stage Mode")
CLOCK = pygame.time.Clock()

FONT_SMALL = pygame.font.SysFont("arial", 17)
FONT_MEDIUM = pygame.font.SysFont("arial", 24, bold=True)
FONT_LARGE = pygame.font.SysFont("arial", 56, bold=True)
FONT_HUGE = pygame.font.SysFont("arial", 78, bold=True)

BG = (7, 10, 24)
GRID = (19, 27, 48)
WHITE = (238, 245, 255)
CYAN = (45, 225, 255)
PINK = (255, 65, 155)
ORANGE = (255, 155, 65)
GREEN = (100, 255, 170)
YELLOW = (255, 220, 95)
PURPLE = (185, 90, 255)

def draw_text(surface, message, font, color, position, center=False):
    image = font.render(str(message), True, color)
    rect = image.get_rect()
    if center:
        rect.center = position
    else:
        rect.topleft = position
    surface.blit(image, rect)
    return rect

def draw_bar(surface, x, y, width, height, value, maximum, color,
             back=(28, 35, 56)):
    pygame.draw.rect(surface, back, (x, y, width, height),
                     border_radius=height // 2)
    ratio = max(0.0, min(1.0, value / maximum)) if maximum else 0
    if ratio > 0:
        pygame.draw.rect(
            surface, color, (x, y, int(width * ratio), height),
            border_radius=height // 2
        )

STAGE_MAPS = [
    ("NEON OUTSKIRTS", (7, 13, 25), (10, 23, 39), (18, 57, 72), (45, 220, 235), (255, 90, 155)),
    ("CYBER DISTRICT", (12, 8, 28), (22, 14, 43), (62, 30, 86), (225, 75, 255), (65, 185, 255)),
    ("THE UNDERCITY", (8, 17, 22), (12, 31, 34), (25, 73, 70), (70, 225, 170), (255, 170, 75)),
    ("DATA HIGHWAY", (6, 13, 30), (10, 24, 49), (25, 61, 100), (65, 165, 255), (120, 245, 255)),
    ("THE CORE GUARDIAN", (17, 7, 28), (30, 12, 45), (78, 25, 105), (195, 85, 255), (255, 90, 185)),
    ("SYNTHETIC WASTELAND", (22, 15, 13), (36, 25, 18), (82, 54, 34), (255, 170, 75), (255, 95, 65)),
    ("BLACK CIRCUIT", (5, 11, 18), (8, 19, 28), (18, 67, 72), (50, 245, 190), (80, 150, 255)),
    ("FRACTURED GRID", (12, 10, 29), (20, 17, 43), (55, 42, 90), (155, 120, 255), (55, 220, 255)),
    ("THE FINAL GATE", (17, 7, 18), (30, 12, 28), (85, 27, 56), (255, 75, 125), (255, 195, 90)),
    ("OVERLORD'S DOMAIN", (8, 5, 20), (15, 9, 32), (53, 21, 72), (255, 55, 105), (165, 75, 255)),
]

def mix_color(a, b, amount):
    return tuple(int(a[i] + (b[i] - a[i]) * amount) for i in range(3))

def build_stage_map(stage):
    """Create a unique, decorative arena floor for each of the ten stages."""
    index = max(0, min(9, stage - 1))
    name, bg, floor, line, accent, second = STAGE_MAPS[index]
    rng = random.Random(8100 + stage * 97)
    surface = pygame.Surface((WIDTH, HEIGHT))
    surface.fill(bg)

    for y in range(0, HEIGHT, 5):
        t = y / max(1, HEIGHT - 1)
        col = mix_color(mix_color(bg, floor, 0.42), bg, t * 0.30)
        pygame.draw.rect(surface, col, (0, y, WIDTH, 5))

    for x in range(25, WIDTH, 50):
        pygame.draw.line(surface, line, (x, 0), (x, HEIGHT), 1)
    for y in range(25, HEIGHT, 50):
        pygame.draw.line(surface, line, (0, y), (WIDTH, y), 1)

    if index == 0:
        # Rooftop blocks and a pair of city streets.
        pygame.draw.rect(surface, (8, 17, 29), (0, 255, WIDTH, 120))
        pygame.draw.rect(surface, line, (0, 255, WIDTH, 120), 2)
        pygame.draw.rect(surface, (8, 17, 29), (415, 0, 170, HEIGHT))
        pygame.draw.rect(surface, line, (415, 0, 170, HEIGHT), 2)
        for x in range(20, WIDTH, 58):
            pygame.draw.line(surface, (65, 85, 95), (x, 312), (x + 28, 312), 3)
        for y in range(20, HEIGHT, 58):
            pygame.draw.line(surface, (65, 85, 95), (500, y), (500, y + 28), 3)
        for rect in [(35, 35, 220, 165), (680, 35, 270, 165),
                     (35, 435, 240, 215), (700, 435, 250, 215)]:
            pygame.draw.rect(surface, (12, 29, 43), rect, border_radius=8)
            pygame.draw.rect(surface, line, rect, 2, border_radius=8)
            x, y, w, h = rect
            for ox in range(x + 18, x + w - 10, 32):
                pygame.draw.line(surface, (27, 67, 79), (ox, y + 14), (ox, y + h - 14), 1)
            pygame.draw.rect(surface, accent, (x + 12, y + 12, 35, 4), border_radius=2)

    elif index == 1:
        for x in range(75, WIDTH, 170):
            for y in range(70, HEIGHT, 150):
                rect = pygame.Rect(x, y, 115, 92)
                pygame.draw.rect(surface, (18, 15, 37), rect, border_radius=7)
                pygame.draw.rect(surface, mix_color(line, second, 0.25), rect, 2, border_radius=7)
                pygame.draw.rect(surface, (30, 22, 52), (x + 12, y + 12, 91, 5), border_radius=2)
                for k in range(3):
                    pygame.draw.circle(surface, second, (x + 22 + k * 32, y + 67), 3)
        for x in (35, WIDTH - 35):
            pygame.draw.line(surface, accent, (x, 0), (x, HEIGHT), 2)
        pygame.draw.line(surface, second, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), 2)
        for x in range(90, WIDTH, 170):
            pygame.draw.line(surface, (95, 45, 120), (x, 0), (x, HEIGHT), 1)

    elif index == 2:
        for y in (145, 350, 555):
            pygame.draw.line(surface, (9, 27, 31), (0, y), (WIDTH, y), 26)
            pygame.draw.line(surface, line, (0, y), (WIDTH, y), 3)
            pygame.draw.line(surface, (48, 112, 92), (0, y - 8), (WIDTH, y - 8), 2)
        for x in (160, 500, 840):
            pygame.draw.line(surface, (9, 27, 31), (x, 0), (x, HEIGHT), 22)
            pygame.draw.line(surface, line, (x, 0), (x, HEIGHT), 3)
        for x, y in [(160, 145), (500, 350), (840, 555), (840, 145), (160, 555)]:
            pygame.draw.circle(surface, (8, 23, 29), (x, y), 43)
            pygame.draw.circle(surface, accent, (x, y), 34, 3)
            pygame.draw.circle(surface, line, (x, y), 24, 2)
            pygame.draw.line(surface, line, (x - 16, y), (x + 16, y), 2)
            pygame.draw.line(surface, line, (x, y - 16), (x, y + 16), 2)
        for _ in range(24):
            x, y = rng.randrange(20, WIDTH - 20), rng.randrange(20, HEIGHT - 20)
            pygame.draw.circle(surface, (28, 65, 57), (x, y), rng.randrange(2, 5))

    elif index == 3:
        for x in (170, 385, 615, 830):
            pygame.draw.rect(surface, (7, 18, 38), (x - 48, 0, 96, HEIGHT))
            pygame.draw.line(surface, accent, (x - 48, 0), (x - 48, HEIGHT), 2)
            pygame.draw.line(surface, accent, (x + 48, 0), (x + 48, HEIGHT), 2)
            for y in range(-10, HEIGHT, 76):
                pygame.draw.line(surface, (65, 110, 150), (x, y), (x, y + 36), 3)
        for y in (120, HEIGHT - 120):
            pygame.draw.line(surface, second, (0, y), (WIDTH, y), 2)
        for x in (70, 285, 500, 715, 930):
            for y in (55, HEIGHT - 55):
                pygame.draw.rect(surface, (14, 35, 62), (x - 24, y - 13, 48, 26), 2, border_radius=5)
                pygame.draw.circle(surface, second, (x, y), 4)

    elif index == 4:
        center = (WIDTH // 2, HEIGHT // 2)
        for radius in (85, 145, 215, 290, 365):
            pygame.draw.circle(surface, (17, 10, 36), center, radius, 2)
            pygame.draw.circle(surface, line, center, radius, 1)
        for angle in range(0, 360, 15):
            rad = math.radians(angle)
            start = (center[0] + int(math.cos(rad) * 95), center[1] + int(math.sin(rad) * 95))
            end = (center[0] + int(math.cos(rad) * 365), center[1] + int(math.sin(rad) * 365))
            pygame.draw.line(surface, (48, 23, 73), start, end, 1)
        pygame.draw.circle(surface, (35, 13, 52), center, 55)
        pygame.draw.circle(surface, accent, center, 55, 3)
        pygame.draw.circle(surface, second, center, 22, 2)
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x = center[0] + int(math.cos(rad) * 320)
            y = center[1] + int(math.sin(rad) * 250)
            pygame.draw.circle(surface, second, (x, y), 7, 2)

    elif index == 5:
        for _ in range(34):
            x, y = rng.randrange(-20, WIDTH), rng.randrange(-20, HEIGHT)
            w, h = rng.randrange(28, 100), rng.randrange(20, 72)
            points = [(x, y), (x + w // 2, y - 5), (x + w, y + h // 3),
                      (x + w - 12, y + h), (x + 8, y + h - 7)]
            col = (35 + rng.randrange(14), 27 + rng.randrange(10), 22 + rng.randrange(8))
            pygame.draw.polygon(surface, col, points)
            pygame.draw.polygon(surface, line, points, 2)
            pygame.draw.line(surface, (105, 70, 42), (x + w // 2, y), (x + w // 2 - 12, y + h // 2), 1)
        for _ in range(18):
            x, y = rng.randrange(25, WIDTH - 25), rng.randrange(25, HEIGHT - 25)
            r = rng.randrange(9, 25)
            pygame.draw.circle(surface, (16, 15, 14), (x, y), r)
            pygame.draw.circle(surface, (110, 67, 39), (x, y), r, 2)
        for y in (95, HEIGHT - 95):
            pygame.draw.line(surface, (120, 70, 40), (35, y), (WIDTH - 35, y), 2)

    elif index == 6:
        for _ in range(38):
            x = rng.randrange(40, WIDTH - 40)
            y = rng.randrange(40, HEIGHT - 40)
            length = rng.randrange(45, 145)
            direction = rng.choice((0, 1, 2, 3))
            points = [(x, y)]
            if direction == 0:
                points += [(x + length, y), (x + length, y + 25)]
            elif direction == 1:
                points += [(x, y + length), (x + 25, y + length)]
            elif direction == 2:
                points += [(x - length, y), (x - length, y - 25)]
            else:
                points += [(x, y - length), (x - 25, y - length)]
            pygame.draw.lines(surface, (22, 83, 78), False, points, 3)
            pygame.draw.lines(surface, accent, False, points, 1)
            pygame.draw.circle(surface, second, points[-1], 4, 1)
        for x in range(50, WIDTH, 100):
            for y in range(50, HEIGHT, 100):
                pygame.draw.circle(surface, (24, 62, 66), (x, y), 2)

    elif index == 7:
        for y in range(-30, HEIGHT + 60, 92):
            for x in range(-30, WIDTH + 60, 112):
                offset = 56 if (y // 92) % 2 else 0
                xx = x + offset
                pts = [(xx, y), (xx + 56, y + 46), (xx, y + 92), (xx - 56, y + 46)]
                pygame.draw.polygon(surface, (20, 17, 42), pts)
                pygame.draw.polygon(surface, (63, 45, 94), pts, 1)
                if rng.random() < 0.42:
                    pygame.draw.line(surface, accent, pts[0], pts[2], 1)
        for _ in range(20):
            x, y = rng.randrange(30, WIDTH - 30), rng.randrange(30, HEIGHT - 30)
            pygame.draw.circle(surface, second, (x, y), rng.randrange(3, 7), 1)

    elif index == 8:
        gate = pygame.Rect(345, 24, 310, 145)
        pygame.draw.rect(surface, (29, 10, 26), gate, border_radius=18)
        pygame.draw.rect(surface, line, gate, 3, border_radius=18)
        inner = gate.inflate(-28, -24)
        pygame.draw.rect(surface, (52, 13, 37), inner, 2, border_radius=12)
        pygame.draw.arc(surface, accent, (370, -80, 260, 310), math.pi, math.tau, 5)
        pygame.draw.line(surface, second, (0, 190), (WIDTH, 190), 2)
        pygame.draw.line(surface, accent, (0, 205), (WIDTH, 205), 1)
        for x in range(55, WIDTH, 90):
            pygame.draw.circle(surface, second, (x, 190), 4)
            pygame.draw.line(surface, line, (x, 205), (x, HEIGHT - 25), 1)
        for radius in (110, 190, 275):
            pygame.draw.circle(surface, (45, 18, 46), (WIDTH // 2, HEIGHT // 2 + 20), radius, 1)
        for x in (65, WIDTH - 65):
            pygame.draw.rect(surface, (35, 15, 29), (x - 18, 270, 36, 220), border_radius=8)
            pygame.draw.rect(surface, accent, (x - 18, 270, 36, 220), 2, border_radius=8)

    else:
        # Overlord's Domain: throne platform, dark radial floor and reactor seal.
        center = (WIDTH // 2, HEIGHT // 2)
        for radius in (75, 135, 205, 285, 370):
            pygame.draw.circle(surface, (29, 13, 48), center, radius, 2)
            pygame.draw.circle(surface, line, center, radius, 1)
        for angle in range(0, 360, 20):
            rad = math.radians(angle)
            pygame.draw.line(surface, (35, 18, 51), center,
                             (center[0] + int(math.cos(rad) * 480),
                              center[1] + int(math.sin(rad) * 340)), 2)
        throne = pygame.Rect(390, 42, 220, 105)
        pygame.draw.rect(surface, (30, 10, 34), throne, border_radius=14)
        pygame.draw.rect(surface, accent, throne, 3, border_radius=14)
        pygame.draw.polygon(surface, (62, 17, 58),
                            [(420, 125), (430, 62), (500, 42), (570, 62), (580, 125)])
        pygame.draw.polygon(surface, second,
                            [(420, 125), (430, 62), (500, 42), (570, 62), (580, 125)], 2)
        pygame.draw.circle(surface, accent, center, 45, 3)
        pygame.draw.circle(surface, second, center, 18, 2)
        for x in (80, WIDTH - 80):
            for y in (230, 470):
                pygame.draw.rect(surface, (25, 12, 39), (x - 26, y - 38, 52, 76), border_radius=8)
                pygame.draw.rect(surface, line, (x - 26, y - 38, 52, 76), 2, border_radius=8)

    # Small luminous floor markers add scale and a consistent arena frame.
    for x, y in ((28, 28), (WIDTH - 28, 28), (28, HEIGHT - 28), (WIDTH - 28, HEIGHT - 28)):
        pygame.draw.circle(surface, accent, (x, y), 7, 2)
        pygame.draw.circle(surface, second, (x, y), 2)
    pygame.draw.rect(surface, mix_color(line, accent, 0.25), (12, 12, WIDTH - 24, HEIGHT - 24), 2, border_radius=12)
    pygame.draw.rect(surface, (8, 12, 24), (18, 18, WIDTH - 36, 28), border_radius=6)
    pygame.draw.line(surface, accent, (28, 44), (WIDTH - 28, 44), 1)

    # A few tiny, fixed-position floor lights (not gameplay objects).
    for _ in range(34):
        x, y = rng.randrange(25, WIDTH - 25), rng.randrange(58, HEIGHT - 35)
        pygame.draw.circle(surface, mix_color(line, accent, 0.35), (x, y), 1)

    return surface

class Player:
    def __init__(self):
        self.pos = Vector2(WIDTH / 2, HEIGHT / 2)
        self.radius = 16
        self.speed = 285
        self.hp = 100
        self.max_hp = 100
        self.damage = 25
        self.fire_delay = 0.23
        self.bullet_speed = 690
        self.bullet_radius = 5
        self.multishot = 1
        self.spread = 12
        self.invulnerable = 0
        self.dash_time = 0
        self.dash_cooldown = 0
        self.dash_cooldown_max = 1.35
        self.dash_direction = Vector2(1, 0)
        self.dash_duration = 0.14

    def movement_direction(self, keys):
        direction = Vector2(
            int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) -
            int(keys[pygame.K_a] or keys[pygame.K_LEFT]),
            int(keys[pygame.K_s] or keys[pygame.K_DOWN]) -
            int(keys[pygame.K_w] or keys[pygame.K_UP]),
        )
        if direction.length_squared() > 0:
            direction = direction.normalize()
        return direction

    def start_dash(self, keys, mouse_pos):
        if self.dash_cooldown > 0:
            return
        direction = self.movement_direction(keys)
        if direction.length_squared() == 0:
            direction = Vector2(mouse_pos) - self.pos
        if direction.length_squared() == 0:
            direction = Vector2(1, 0)
        self.dash_direction = direction.normalize()
        self.dash_time = self.dash_duration
        self.dash_cooldown = self.dash_cooldown_max
        self.invulnerable = max(self.invulnerable, 0.22)

    def update(self, dt, keys):
        self.invulnerable = max(0, self.invulnerable - dt)
        self.dash_cooldown = max(0, self.dash_cooldown - dt)

        if self.dash_time > 0:
            self.dash_time -= dt
            self.pos += self.dash_direction * 900 * dt
        else:
            self.pos += self.movement_direction(keys) * self.speed * dt

        self.pos.x = max(self.radius, min(WIDTH - self.radius, self.pos.x))
        self.pos.y = max(self.radius, min(HEIGHT - self.radius, self.pos.y))

    def shoot(self, target):
        direction = Vector2(target) - self.pos
        if direction.length_squared() == 0:
            direction = Vector2(1, 0)
        direction = direction.normalize()

        if self.multishot == 1:
            angles = [0]
        else:
            start = -self.spread * (self.multishot - 1) / 2
            angles = [start + i * self.spread for i in range(self.multishot)]

        shots = []
        for angle in angles:
            shot_direction = direction.rotate(angle)
            shots.append(Bullet(
                self.pos + shot_direction * 22,
                shot_direction,
                self.bullet_speed,
                self.damage,
                self.bullet_radius,
            ))
        return shots

    def draw(self, surface, mouse_pos):
        center = (int(self.pos.x), int(self.pos.y))
        for extra, alpha in ((13, 35), (7, 55)):
            glow = pygame.Surface(
                (self.radius * 4, self.radius * 4), pygame.SRCALPHA
            )
            pygame.draw.circle(
                glow, (*CYAN, alpha),
                (self.radius * 2, self.radius * 2), self.radius + extra
            )
            surface.blit(
                glow,
                (center[0] - self.radius * 2, center[1] - self.radius * 2)
            )

        color = (WHITE if self.invulnerable > 0 and
                 int(self.invulnerable * 18) % 2 == 0 else CYAN)
        pygame.draw.circle(surface, color, center, self.radius)
        pygame.draw.circle(surface, (10, 55, 75), center, self.radius - 6)

        aim = Vector2(mouse_pos) - self.pos
        if aim.length_squared() > 0:
            aim.scale_to_length(27)
            pygame.draw.line(
                surface, WHITE, center,
                (int(self.pos.x + aim.x), int(self.pos.y + aim.y)), 3
            )

class Bullet:
    def __init__(self, pos, direction, speed, damage, radius):
        self.pos = Vector2(pos)
        self.direction = Vector2(direction)
        self.speed = speed
        self.damage = damage
        self.radius = radius
        self.life = 1.5

    def update(self, dt):
        self.pos += self.direction * self.speed * dt
        self.life -= dt

    def draw(self, surface):
        point = (int(self.pos.x), int(self.pos.y))
        pygame.draw.circle(surface, (15, 90, 115), point, self.radius + 4)
        pygame.draw.circle(surface, CYAN, point, self.radius)


class Enemy:
    def __init__(self, pos, kind, stage):
        self.pos = Vector2(pos)
        self.kind = kind

        if kind == "runner":
            self.radius = 12
            self.speed = 145 + stage * 4
            self.hp = 27 + stage * 4
            self.color = ORANGE
            self.points = 15
            self.contact_damage = 12
        elif kind == "boss":
            self.radius = 34
            self.speed = 62 + stage * 2
            self.hp = 520 + stage * 115
            self.color = PURPLE
            self.points = 250 + stage * 25
            self.contact_damage = 25
        else:
            self.radius = 17
            self.speed = 76 + stage * 3
            self.hp = 65 + stage * 7
            self.color = PINK
            self.points = 10
            self.contact_damage = 12

        self.max_hp = self.hp

    def update(self, dt, target):
        direction = Vector2(target) - self.pos
        if direction.length_squared() > 0:
            self.pos += direction.normalize() * self.speed * dt

    def draw(self, surface):
        center = (int(self.pos.x), int(self.pos.y))

        if self.kind == "boss":
            pygame.draw.circle(surface, (65, 25, 105), center,
                               self.radius + 12, 4)
            pygame.draw.circle(surface, (115, 45, 175), center,
                               self.radius + 5)
            pygame.draw.circle(surface, self.color, center, self.radius)
            pygame.draw.circle(surface, (45, 15, 75), center, 15)
            pygame.draw.circle(surface, WHITE,
                               (center[0] - 9, center[1] - 5), 4)
            pygame.draw.circle(surface, WHITE,
                               (center[0] + 9, center[1] - 5), 4)
            pygame.draw.line(surface, WHITE,
                             (center[0] - 9, center[1] + 10),
                             (center[0] + 9, center[1] + 10), 3)
            draw_bar(
                surface, center[0] - 39, center[1] - self.radius - 17,
                78, 7, self.hp, self.max_hp, PURPLE, (45, 25, 65)
            )
            return

        pygame.draw.circle(surface, (52, 20, 55), center, self.radius + 5)
        pygame.draw.circle(surface, self.color, center, self.radius)
        pygame.draw.circle(surface, (45, 14, 38), center,
                           max(3, self.radius // 3))
        pygame.draw.circle(surface, WHITE,
                           (center[0] - 4, center[1] - 3), 2)
        pygame.draw.circle(surface, WHITE,
                           (center[0] + 4, center[1] - 3), 2)

class Orb:
    def __init__(self, pos, value):
        self.pos = Vector2(pos)
        self.value = value
        self.radius = 7
        self.life = 12

    def update(self, dt, player):
        self.life -= dt
        distance = self.pos.distance_to(player.pos)
        if 0 < distance < 125:
            direction = player.pos - self.pos
            self.pos += direction.normalize() * (220 + (125 - distance) * 3) * dt

    def draw(self, surface):
        center = (int(self.pos.x), int(self.pos.y))
        pygame.draw.circle(surface, (25, 85, 70), center, self.radius + 4)
        pygame.draw.circle(surface, GREEN, center, self.radius)
        pygame.draw.circle(surface, (225, 255, 235), center, 2)

class Particle:
    def __init__(self, pos, color):
        self.pos = Vector2(pos)
        angle = random.uniform(0, math.tau)
        speed = random.uniform(45, 210)
        self.velocity = Vector2(math.cos(angle), math.sin(angle)) * speed
        self.color = color
        self.life = random.uniform(0.2, 0.48)
        self.max_life = self.life
        self.radius = random.randint(2, 4)

    def update(self, dt):
        self.pos += self.velocity * dt
        self.velocity *= 0.92
        self.life -= dt

    def draw(self, surface):
        radius = max(1, int(self.radius * self.life / self.max_life))
        pygame.draw.circle(
            surface, self.color,
            (int(self.pos.x), int(self.pos.y)), radius
        )

UPGRADES = [
    ("Rapid Fire", "Shoot 18% faster", "fire"),
    ("Heavy Bullets", "Increase bullet damage by 10", "damage"),
    ("Vitality", "Restore 30 HP and gain 10 max HP", "health"),
    ("Swift Boots", "Move 12% faster", "speed"),
    ("Double Shot", "Fire one extra bullet each shot", "shot"),
    ("Long Range", "Bullets travel 20% faster", "range"),
    ("Big Rounds", "Increase bullet size", "size"),
    ("Dash Drive", "Dash recharges 25% faster", "dash"),
]

class Game:
    STAGE_NAMES = [
        "NEON OUTSKIRTS",
        "CYBER DISTRICT",
        "THE UNDERCITY",
        "DATA HIGHWAY",
        "THE CORE GUARDIAN",
        "SYNTHETIC WASTELAND",
        "BLACK CIRCUIT",
        "FRACTURED GRID",
        "THE FINAL GATE",
        "OVERLORD'S DOMAIN",
    ]

    def __init__(self):
        self.running = True
        self.state = "menu"
        self.stars = [
            (random.randrange(WIDTH), random.randrange(HEIGHT),
             random.choice((1, 1, 2)))
            for _ in range(85)
        ]
        self.reset_values()

    def target_for_stage(self, stage):
        return 8 + (stage - 1) * 3

    def stage_name(self):
        return self.STAGE_NAMES[min(self.stage - 1, len(self.STAGE_NAMES) - 1)]

    def reset_values(self):
        self.player = Player()
        self.bullets = []
        self.enemies = []
        self.orbs = []
        self.particles = []
        self.score = 0
        self.level = 1
        self.xp = 0
        self.xp_needed = 80
        self.elapsed = 0
        self.spawn_timer = 0.8
        self.shot_timer = 0
        self.stage = 1
        self.total_stages = 10
        self.stage_kills = 0
        self.stage_target = self.target_for_stage(self.stage)
        self.boss_spawned = False
        self.upgrade_choices = []
        self.map_surface = build_stage_map(self.stage)

    def start_game(self):
        self.reset_values()
        self.state = "playing"

    def create_enemy(self):
        side = random.randrange(4)
        margin = 35
        if side == 0:
            pos = (random.randrange(WIDTH), -margin)
        elif side == 1:
            pos = (WIDTH + margin, random.randrange(HEIGHT))
        elif side == 2:
            pos = (random.randrange(WIDTH), HEIGHT + margin)
        else:
            pos = (-margin, random.randrange(HEIGHT))

        runner_chance = min(0.18 + self.stage * 0.025, 0.48)
        kind = "runner" if random.random() < runner_chance else "normal"
        self.enemies.append(Enemy(pos, kind, self.stage))

    def spawn_boss(self):
        self.enemies.append(Enemy((WIDTH / 2, 105), "boss", self.stage))
        self.boss_spawned = True
        self.add_particles((WIDTH / 2, 105), PURPLE, 28)

    def add_particles(self, pos, color, amount=9):
        for _ in range(amount):
            self.particles.append(Particle(pos, color))

    def kill_enemy(self, enemy):
        self.score += enemy.points
        particle_count = 22 if enemy.kind == "boss" else 12
        self.add_particles(enemy.pos, enemy.color, particle_count)

        if enemy.kind == "boss":
            self.orbs.append(Orb(enemy.pos, 35))
        else:
            self.orbs.append(Orb(
                enemy.pos, 12 if enemy.kind == "runner" else 10
            ))
            self.stage_kills += 1

    def complete_stage(self):
        self.score += self.stage * 100
        self.player.hp = min(self.player.max_hp, self.player.hp + 20)
        self.bullets.clear()
        if self.stage >= self.total_stages:
            self.state = "victory"
        else:
            self.state = "stage_clear"

    def next_stage(self):
        self.stage += 1
        self.stage_kills = 0
        self.stage_target = self.target_for_stage(self.stage)
        self.boss_spawned = False
        self.map_surface = build_stage_map(self.stage)
        self.enemies.clear()
        self.bullets.clear()
        self.spawn_timer = 1.0
        self.player.invulnerable = 1.5
        self.state = "playing"

    def gain_xp(self, amount):
        self.xp += amount
        if self.xp >= self.xp_needed:
            self.xp -= self.xp_needed
            self.level += 1
            self.xp_needed = int(self.xp_needed * 1.28)
            self.upgrade_choices = random.sample(UPGRADES, 3)
            self.state = "upgrade"

    def choose_upgrade(self, index):
        if not 0 <= index < len(self.upgrade_choices):
            return

        effect = self.upgrade_choices[index][2]
        player = self.player

        if effect == "fire":
            player.fire_delay *= 0.82
        elif effect == "damage":
            player.damage += 10
        elif effect == "health":
            player.max_hp += 10
            player.hp = min(player.max_hp, player.hp + 30)
        elif effect == "speed":
            player.speed *= 1.12
        elif effect == "shot":
            player.multishot = min(5, player.multishot + 1)
        elif effect == "range":
            player.bullet_speed *= 1.2
        elif effect == "size":
            player.bullet_radius = min(10, player.bullet_radius + 2)
        elif effect == "dash":
            player.dash_cooldown_max = max(
                0.65, player.dash_cooldown_max * 0.75
            )
            player.dash_cooldown = min(
                player.dash_cooldown, player.dash_cooldown_max
            )

        if self.xp >= self.xp_needed:
            self.xp -= self.xp_needed
            self.level += 1
            self.xp_needed = int(self.xp_needed * 1.28)
            self.upgrade_choices = random.sample(UPGRADES, 3)
            self.state = "upgrade"
        else:
            self.state = "playing"

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if self.state == "menu":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.start_game()

                elif self.state == "playing":
                    if event.key in (pygame.K_ESCAPE, pygame.K_p):
                        self.state = "paused"
                    elif event.key == pygame.K_SPACE:
                        self.player.start_dash(
                            pygame.key.get_pressed(), pygame.mouse.get_pos()
                        )

                elif self.state == "paused":
                    if event.key in (pygame.K_ESCAPE, pygame.K_p):
                        self.state = "playing"
                    elif event.key == pygame.K_q:
                        self.state = "menu"

                elif self.state == "upgrade":
                    if event.key in (pygame.K_1, pygame.K_KP1):
                        self.choose_upgrade(0)
                    elif event.key in (pygame.K_2, pygame.K_KP2):
                        self.choose_upgrade(1)
                    elif event.key in (pygame.K_3, pygame.K_KP3):
                        self.choose_upgrade(2)

                elif self.state == "stage_clear":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.next_stage()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "menu"

                elif self.state in ("gameover", "victory"):
                    if event.key in (pygame.K_RETURN, pygame.K_r):
                        self.start_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "menu"

    def update(self, dt):
        if self.state != "playing":
            return

        keys = pygame.key.get_pressed()
        self.elapsed += dt
        self.player.update(dt, keys)

        self.shot_timer -= dt
        if pygame.mouse.get_pressed()[0] and self.shot_timer <= 0:
            self.bullets.extend(self.player.shoot(pygame.mouse.get_pos()))
            self.shot_timer = self.player.fire_delay

        # Spawn a limited number of enemies until the stage objective is met.
        boss_stage = self.stage % 5 == 0
        max_alive = min(4 + self.stage, 13)
        if self.stage_kills < self.stage_target and len(self.enemies) < max_alive:
            self.spawn_timer -= dt
            spawn_delay = max(0.32, 1.05 - self.stage * 0.055)
            if self.spawn_timer <= 0:
                self.create_enemy()
                self.spawn_timer = spawn_delay * random.uniform(0.72, 1.18)

        for enemy in self.enemies:
            enemy.update(dt, self.player.pos)
            distance = enemy.pos.distance_to(self.player.pos)
            if distance < enemy.radius + self.player.radius:
                if self.player.invulnerable <= 0:
                    self.player.hp -= enemy.contact_damage
                    self.player.invulnerable = 0.75
                    push = self.player.pos - enemy.pos
                    if push.length_squared() > 0:
                        self.player.pos += push.normalize() * 22
                    self.add_particles(self.player.pos, PINK, 8)

                    if self.player.hp <= 0:
                        self.player.hp = 0
                        self.state = "gameover"
                        return

        for bullet in self.bullets[:]:
            bullet.update(dt)
            outside = (
                bullet.life <= 0 or bullet.pos.x < -20 or
                bullet.pos.x > WIDTH + 20 or bullet.pos.y < -20 or
                bullet.pos.y > HEIGHT + 20
            )
            if outside:
                self.bullets.remove(bullet)
                continue

            for enemy in self.enemies[:]:
                if bullet.pos.distance_to(enemy.pos) < bullet.radius + enemy.radius:
                    enemy.hp -= bullet.damage
                    self.add_particles(bullet.pos, CYAN, 3)
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    if enemy.hp <= 0 and enemy in self.enemies:
                        self.kill_enemy(enemy)
                        self.enemies.remove(enemy)
                    break

        for orb in self.orbs[:]:
            orb.update(dt, self.player)
            if orb.life <= 0:
                self.orbs.remove(orb)
            elif orb.pos.distance_to(self.player.pos) < orb.radius + self.player.radius + 3:
                self.orbs.remove(orb)
                self.gain_xp(orb.value)
                if self.state == "upgrade":
                    break

        for particle in self.particles[:]:
            particle.update(dt)
            if particle.life <= 0:
                self.particles.remove(particle)

        if self.state != "playing":
            return

        if self.stage_kills >= self.stage_target and not self.enemies:
            if boss_stage and not self.boss_spawned:
                self.spawn_boss()
            elif not boss_stage or (
                self.boss_spawned and
                not any(enemy.kind == "boss" for enemy in self.enemies)
            ):
                self.complete_stage()

    def draw_animated_map(self):
        """Draw lightweight animated effects that make each stage feel alive."""
        t = pygame.time.get_ticks() / 1000.0
        index = max(0, min(9, self.stage - 1))
        _, _, _, line, accent, second = STAGE_MAPS[index]

        for n in range(24):
            speed = 9 + (n % 5) * 7
            x = int((n * 173 + t * speed) % WIDTH)
            y = int((n * 97 + math.sin(t * 0.8 + n) * 10) % HEIGHT)
            pulse = 0.25 + 0.25 * (0.5 + 0.5 * math.sin(t * 2.0 + n))
            color = mix_color(line, accent, pulse)
            pygame.draw.circle(SCREEN, color, (x, y), 1 if n % 3 else 2)

        if index == 0:
            for row, offset in ((286, 0), (342, 85)):
                x = int((t * 115 + offset) % (WIDTH + 35)) - 25
                pygame.draw.line(SCREEN, accent, (x, row), (x + 20, row), 3)
            for column, offset in ((472, 0), (528, 50)):
                y = int((t * 100 + offset) % (HEIGHT + 30)) - 15
                pygame.draw.line(SCREEN, second, (column, y), (column, y + 18), 3)

        elif index == 1:
            for x in range(87, WIDTH, 170):
                for y in range(82, HEIGHT, 150):
                    pulse = 0.25 + 0.55 * (0.5 + 0.5 * math.sin(t * 2.4 + x * 0.02 + y * 0.03))
                    color = mix_color(line, second, pulse)
                    pygame.draw.circle(SCREEN, color, (x + 22, y + 67), 3)
            sweep_y = int((t * 48) % (HEIGHT + 80)) - 40
            pygame.draw.line(SCREEN, accent, (0, sweep_y), (WIDTH, sweep_y), 1)

        elif index == 2:
            for row, offset in ((145, 0), (350, 110), (555, 220)):
                x = int((t * 145 + offset) % WIDTH)
                pygame.draw.circle(SCREEN, accent, (x, row), 5, 2)
                pygame.draw.circle(SCREEN, second, (x, row), 2)
            for column, offset in ((160, 0), (500, 1.7), (840, 3.2)):
                y = int((HEIGHT - ((t * 55 + offset * 70) % (HEIGHT + 30))))
                pygame.draw.circle(SCREEN, second, (column, y), 3, 1)
                pygame.draw.circle(SCREEN, line, (column + 8, (y + 55) % HEIGHT), 2)

        elif index == 3:
            for column in (170, 385, 615, 830):
                for n in range(7):
                    y = int((n * 112 + t * 155) % (HEIGHT + 65)) - 32
                    pygame.draw.line(SCREEN, second, (column, y), (column, y + 22), 3)
            glow_y = int((t * 90) % (HEIGHT + 30)) - 15
            pygame.draw.line(SCREEN, accent, (120, glow_y), (880, glow_y), 1)

        elif index == 4:

            cx, cy = WIDTH // 2, HEIGHT // 2
            for arm in range(8):
                angle = t * 0.55 + arm * math.tau / 8
                inner = 105
                outer = 350
                start = (cx + int(math.cos(angle) * inner), cy + int(math.sin(angle) * inner))
                end = (cx + int(math.cos(angle) * outer), cy + int(math.sin(angle) * outer))
                pygame.draw.line(SCREEN, mix_color(line, accent, 0.55), start, end, 1)
            radius = 70 + int((math.sin(t * 2.2) + 1) * 13)
            pygame.draw.circle(SCREEN, accent, (cx, cy), radius, 2)
            pygame.draw.circle(SCREEN, second, (cx, cy), radius + 7, 1)

        elif index == 5:

            for n in range(42):
                x = int((n * 127 + t * (22 + n % 4 * 10)) % (WIDTH + 20)) - 10
                y = int((n * 61 + t * (9 + n % 3 * 5)) % (HEIGHT + 20)) - 10
                length = 5 + n % 5
                pygame.draw.line(SCREEN, mix_color(line, accent, 0.35),
                                 (x, y), (x + length, y - 2), 1)

        elif index == 6:

            for n, (x0, y0) in enumerate(((80, 120), (250, 270), (500, 160),
                                          (740, 430), (900, 220), (350, 570))):
                phase = (t * 95 + n * 93) % 210
                if phase < 105:
                    pos = (int(x0 + phase), y0)
                else:
                    pos = (x0 + 105, int(y0 + phase - 105))
                pygame.draw.circle(SCREEN, second, pos, 5, 1)
                pygame.draw.circle(SCREEN, accent, pos, 2)

        elif index == 7:
            # Expanding rings ripple from selected fractured-grid nodes.
            for n, center in enumerate(((170, 170), (500, 350), (820, 520), (790, 150))):
                radius = 8 + int((t * 38 + n * 24) % 62)
                pygame.draw.circle(SCREEN, mix_color(line, second, 0.65),
                                   center, radius, 1)
                pygame.draw.circle(SCREEN, accent, center, 4, 1)

        elif index == 8:
            # Final Gate portal: two rotating arcs and travelling energy beads.
            gate_rect = pygame.Rect(365, 8, 270, 175)
            start_angle = t * 1.1
            pygame.draw.arc(SCREEN, accent, gate_rect,
                            start_angle, start_angle + math.pi * 1.25, 4)
            pygame.draw.arc(SCREEN, second, gate_rect.inflate(-22, -18),
                            -start_angle, -start_angle + math.pi * 1.1, 3)
            for n in range(5):
                x = int((t * 105 + n * 205) % WIDTH)
                pygame.draw.circle(SCREEN, second, (x, 190), 4)

        else:
            # The Overlord arena has a rotating seal and orbiting energy nodes.
            cx, cy = WIDTH // 2, HEIGHT // 2
            for arm in range(12):
                angle = -t * 0.32 + arm * math.tau / 12
                x = cx + int(math.cos(angle) * 300)
                y = cy + int(math.sin(angle) * 230)
                pygame.draw.line(SCREEN, mix_color(line, accent, 0.6),
                                 (cx, cy), (x, y), 1)
                pygame.draw.circle(SCREEN, second, (x, y), 4, 1)
            seal_radius = 52 + int((math.sin(t * 1.7) + 1) * 12)
            pygame.draw.circle(SCREEN, accent, (cx, cy), seal_radius, 2)
            pygame.draw.circle(SCREEN, second, (cx, cy), seal_radius + 12, 1)

    def draw_background(self):
        # Every stage owns a different handcrafted floor layout and palette.
        SCREEN.blit(self.map_surface, (0, 0))
        self.draw_animated_map()
        # Ambient stars drift slowly instead of staying completely static.
        t = pygame.time.get_ticks() / 1000.0
        for index, (x, y, radius) in enumerate(self.stars):
            drift_x = int((x + t * (5 + radius * 3)) % WIDTH)
            drift_y = int(y + math.sin(t * 0.7 + index) * 2)
            pygame.draw.circle(SCREEN, (42, 57, 83),
                               (drift_x, drift_y), radius)

    def draw_world(self):
        for orb in self.orbs:
            orb.draw(SCREEN)
        for bullet in self.bullets:
            bullet.draw(SCREEN)
        for enemy in self.enemies:
            enemy.draw(SCREEN)
        for particle in self.particles:
            particle.draw(SCREEN)
        self.player.draw(SCREEN, pygame.mouse.get_pos())

    def draw_hud(self):
        draw_text(SCREEN, "NEON ARENA", FONT_MEDIUM, CYAN, (22, 16))
        draw_text(SCREEN, f"SCORE  {self.score:06d}", FONT_SMALL, WHITE,
                  (WIDTH - 180, 20))
        draw_text(SCREEN, f"STAGE {self.stage:02d}/{self.total_stages}",
                  FONT_SMALL, ORANGE, (WIDTH - 180, 45))
        draw_text(SCREEN, f"{self.stage_kills}/{self.stage_target} ENEMIES",
                  FONT_SMALL, WHITE, (WIDTH - 180, 69))
        map_color = STAGE_MAPS[self.stage - 1][4]
        draw_text(SCREEN, self.stage_name(), FONT_SMALL, map_color,
                  (WIDTH - 180, 93))

        draw_text(SCREEN, "HP", FONT_SMALL, WHITE, (24, 55))
        draw_bar(SCREEN, 58, 57, 190, 13, self.player.hp,
                 self.player.max_hp, PINK)
        draw_text(SCREEN, f"{int(self.player.hp)}/{self.player.max_hp}",
                  FONT_SMALL, WHITE, (257, 51))

        draw_text(SCREEN, f"LEVEL {self.level}", FONT_SMALL, YELLOW,
                  (24, 82))
        draw_bar(SCREEN, 95, 86, 153, 10, self.xp, self.xp_needed, GREEN)
        draw_text(SCREEN, f"{self.xp}/{self.xp_needed} XP", FONT_SMALL,
                  WHITE, (257, 78))

        draw_text(SCREEN, "DASH", FONT_SMALL, WHITE, (24, 111))
        draw_bar(
            SCREEN, 78, 115, 170, 8,
            self.player.dash_cooldown_max - self.player.dash_cooldown,
            self.player.dash_cooldown_max, CYAN
        )

        boss = next(
            (enemy for enemy in self.enemies if enemy.kind == "boss"), None
        )
        if boss:
            draw_text(SCREEN, "BOSS", FONT_SMALL, PURPLE,
                      (WIDTH // 2 - 180, 145))
            draw_bar(SCREEN, WIDTH // 2 - 125, 148, 305, 12,
                     boss.hp, boss.max_hp, PURPLE, (45, 25, 65))

        draw_text(
            SCREEN,
            "WASD move  |  Mouse aim & shoot  |  SPACE dash  |  P pause",
            FONT_SMALL, (135, 155, 185),
            (WIDTH // 2, HEIGHT - 25), center=True
        )

    def draw_menu(self):
        self.draw_background()
        draw_text(SCREEN, "NEON", FONT_HUGE, CYAN,
                  (WIDTH // 2, 190), center=True)
        draw_text(SCREEN, "ARENA", FONT_HUGE, PINK,
                  (WIDTH // 2, 275), center=True)
        draw_text(
            SCREEN,
            "CLEAR 10 STAGES. DEFEAT THE BOSSES. SAVE THE NEON CITY.",
            FONT_SMALL, WHITE, (WIDTH // 2, 355), center=True
        )
        pygame.draw.rect(SCREEN, (17, 28, 52),
                         (310, 415, 380, 72), border_radius=14)
        pygame.draw.rect(SCREEN, CYAN, (310, 415, 380, 72),
                         2, border_radius=14)
        draw_text(SCREEN, "PRESS ENTER TO PLAY", FONT_MEDIUM, WHITE,
                  (WIDTH // 2, 451), center=True)
        draw_text(
            SCREEN,
            "WASD / ARROWS: MOVE     MOUSE: AIM & SHOOT     SPACE: DASH",
            FONT_SMALL, (155, 175, 205), (WIDTH // 2, 535), center=True
        )
        draw_text(
            SCREEN,
            "Every 5th stage has a boss. Collect energy orbs to upgrade.",
            FONT_SMALL, GREEN, (WIDTH // 2, 568), center=True
        )
        draw_text(
            SCREEN, "10 STAGES  |  2 BOSS FIGHTS  |  FINAL VICTORY",
            FONT_SMALL, (180, 145, 230), (WIDTH // 2, 605), center=True
        )

    def draw_overlay(self, title, subtitle):
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((3, 5, 15, 205))
        SCREEN.blit(shade, (0, 0))
        draw_text(SCREEN, title, FONT_LARGE, CYAN,
                  (WIDTH // 2, 245), center=True)
        draw_text(SCREEN, subtitle, FONT_SMALL, WHITE,
                  (WIDTH // 2, 315), center=True)

    def draw_upgrade(self):
        self.draw_world()
        self.draw_hud()
        shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        shade.fill((3, 5, 15, 220))
        SCREEN.blit(shade, (0, 0))
        draw_text(SCREEN, "LEVEL UP!", FONT_LARGE, GREEN,
                  (WIDTH // 2, 150), center=True)
        draw_text(SCREEN, "CHOOSE ONE UPGRADE", FONT_SMALL, WHITE,
                  (WIDTH // 2, 205), center=True)

        card_width, card_height, gap = 230, 205, 22
        total_width = card_width * 3 + gap * 2
        start_x = (WIDTH - total_width) // 2

        for index, upgrade in enumerate(self.upgrade_choices):
            name, description, _ = upgrade
            x = start_x + index * (card_width + gap)
            rect = pygame.Rect(x, 270, card_width, card_height)
            pygame.draw.rect(SCREEN, (15, 28, 48), rect,
                             border_radius=15)
            pygame.draw.rect(SCREEN, (45, 210, 235), rect, 2,
                             border_radius=15)
            draw_text(SCREEN, f"[{index + 1}]", FONT_MEDIUM, YELLOW,
                      (rect.centerx, rect.y + 38), center=True)
            draw_text(SCREEN, name, FONT_MEDIUM, CYAN,
                      (rect.centerx, rect.y + 91), center=True)
            draw_text(SCREEN, description, FONT_SMALL, WHITE,
                      (rect.centerx, rect.y + 137), center=True)

        draw_text(SCREEN, "Press 1, 2 or 3 to select", FONT_SMALL,
                  (175, 195, 220), (WIDTH // 2, 535), center=True)

    def draw(self):
        if self.state == "menu":
            self.draw_menu()
        else:
            self.draw_background()
            self.draw_world()
            self.draw_hud()

            if self.state == "paused":
                self.draw_overlay(
                    "PAUSED",
                    "Press P or ESC to continue  |  Press Q for main menu"
                )
            elif self.state == "upgrade":
                self.draw_upgrade()
            elif self.state == "stage_clear":
                self.draw_overlay(
                    "STAGE CLEARED!",
                    f"{self.stage_name()}  |  Bonus +{self.stage * 100}  |  "
                    "+20 HP  |  ENTER: NEXT STAGE"
                )
            elif self.state == "gameover":
                self.draw_overlay(
                    "GAME OVER",
                    f"Reached stage {self.stage}/{self.total_stages}  |  "
                    f"Score: {self.score}  |  Press R to retry"
                )
            elif self.state == "victory":
                self.draw_overlay(
                    "CITY SAVED!",
                    f"You cleared all 10 stages!  Final score: {self.score}  |  "
                    "Press R to play again"
                )

        pygame.display.flip()

    def run(self):
        while self.running:
            dt = min(CLOCK.tick(FPS) / 1000.0, 0.033)
            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    Game().run()