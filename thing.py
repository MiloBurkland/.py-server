import pygame
import random
import math

# Initialize pygame
pygame.init()

# Screen setup
WIDTH = 1000
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shadow Run")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)

# Player
player = {
    "x": WIDTH // 2,
    "y": HEIGHT // 2,
    "size": 30,
    "speed": 6,
    "color": (0, 255, 255)
}

# Game variables
score = 0
game_over = False

# Enemy list
enemies = []

# Particle list
particles = []

def spawn_enemy():
    size = random.randint(20, 45)

    side = random.randint(0, 3)

    if side == 0:
        x = random.randint(0, WIDTH)
        y = -50
    elif side == 1:
        x = WIDTH + 50
        y = random.randint(0, HEIGHT)
    elif side == 2:
        x = random.randint(0, WIDTH)
        y = HEIGHT + 50
    else:
        x = -50
        y = random.randint(0, HEIGHT)

    enemy = {
        "x": x,
        "y": y,
        "size": size,
        "speed": random.uniform(1.5, 3.5),
        "color": (
            random.randint(50,255),
            random.randint(50,255),
            random.randint(50,255)
        )
    }

    enemies.append(enemy)

def create_explosion(x, y):
    for _ in range(40):
        particle = {
            "x": x,
            "y": y,
            "dx": random.uniform(-6, 6),
            "dy": random.uniform(-6, 6),
            "life": random.randint(20, 50)
        }
        particles.append(particle)

spawn_timer = 0

running = True

while running:

    clock.tick(60)

    screen.fill((10, 10, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:

        # Movement
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player["y"] -= player["speed"]

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player["y"] += player["speed"]

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player["x"] -= player["speed"]

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player["x"] += player["speed"]

        # Clamp player
        player["x"] = max(0, min(WIDTH - player["size"], player["x"]))
        player["y"] = max(0, min(HEIGHT - player["size"], player["y"]))

        # Spawn enemies
        spawn_timer += 1

        if spawn_timer > 40:
            spawn_enemy()
            spawn_timer = 0

        # Enemy movement
        for enemy in enemies:

            dx = player["x"] - enemy["x"]
            dy = player["y"] - enemy["y"]

            dist = math.sqrt(dx**2 + dy**2)

            if dist != 0:
                enemy["x"] += dx / dist * enemy["speed"]
                enemy["y"] += dy / dist * enemy["speed"]

            # Collision
            if dist < player["size"] + enemy["size"] - 10:
                game_over = True
                create_explosion(player["x"], player["y"])

        score += 1

    # Draw player
    pygame.draw.rect(
        screen,
        player["color"],
        (
            player["x"],
            player["y"],
            player["size"],
            player["size"]
        )
    )

    # Draw enemies
    for enemy in enemies:
        pygame.draw.circle(
            screen,
            enemy["color"],
            (int(enemy["x"]), int(enemy["y"])),
            enemy["size"]
        )

    # Draw particles
    for particle in particles[:]:

        particle["x"] += particle["dx"]
        particle["y"] += particle["dy"]

        particle["life"] -= 1

        pygame.draw.circle(
            screen,
            (255,255,255),
            (int(particle["x"]), int(particle["y"])),
            3
        )

        if particle["life"] <= 0:
            particles.remove(particle)

    # Score text
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (20, 20))

    # Game over
    if game_over:
        over_text = big_font.render("GAME OVER", True, (255,50,50))
        screen.blit(over_text, (WIDTH//2 - 180, HEIGHT//2 - 50))

    pygame.display.flip()

pygame.quit()