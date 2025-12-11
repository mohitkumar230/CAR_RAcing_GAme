import pygame
import random
import sys

# -----------------------------------
# 1. SETUP aur Initialization
# -----------------------------------
pygame.init()

# Screen ki size
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Easy Bike Racer")
clock = pygame.time.Clock()
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# -----------------------------------
# 2. OBJECTS (Player aur Obstacle)
# -----------------------------------

# Player (Bike) ki properties
player_size = 30
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - 50
player_speed = 5

# Obstacle ki properties
obstacle_size = 40
obstacle_x = random.randrange(0, WIDTH - obstacle_size)
obstacle_y = -100 # Screen se bahar upar ki taraf
obstacle_speed = 4

# -----------------------------------
# 3. GAME FUNCTIONS
# -----------------------------------

def draw_player(x, y):
    # Player ko screen par BLUE color ke rectangle se draw karein
    pygame.draw.rect(screen, BLUE, (x, y, player_size, player_size))

def draw_obstacle(x, y):
    # Obstacle ko screen par RED color ke rectangle se draw karein
    pygame.draw.rect(screen, RED, (x, y, obstacle_size, obstacle_size))

def check_collision(px, py, ox, oy):
    # Collision check karne ke liye simple bounding box logic
    # Agar player ka x area aur obstacle ka x area overlap ho, aur y area bhi overlap ho
    if (px < ox + obstacle_size and px + player_size > ox and
        py < oy + obstacle_size and py + player_size > oy):
        return True
    return False

# -----------------------------------
# 4. MAIN GAME LOOP
# -----------------------------------
running = True
score = 0
font = pygame.font.Font(None, 30)

while running:
    # Set FPS (Game ki speed)
    clock.tick(FPS)
    
    # 4a. Event Handling (Player control)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # Key press se Player ko move karna
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # 4b. Obstacle Movement
    obstacle_y += obstacle_speed

    # Agar obstacle screen se bahar chala gaya
    if obstacle_y > HEIGHT:
        obstacle_y = -obstacle_size # Wapas upar le aao
        obstacle_x = random.randrange(0, WIDTH - obstacle_size) # Nayi random position
        score += 1 # Score badhao
        obstacle_speed += 0.5 # Har naye obstacle par speed badhao

    # 4c. Collision Check
    if check_collision(player_x, player_y, obstacle_x, obstacle_y):
        running = False # Game Over!

    # 4d. Drawing (Screen Update)
    screen.fill(BLACK) # Screen ko Black color se fill karo (Background)
    
    # Player aur Obstacle ko draw karo
    draw_player(player_x, player_y)
    draw_obstacle(obstacle_x, obstacle_y)
    
    # Score display karna
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Sab kuch screen par dikhao
    pygame.display.flip()

# -----------------------------------
# 5. GAME END
# -----------------------------------
print(f"Game Over! Final Score: {score}")
pygame.quit()
sys.exit()