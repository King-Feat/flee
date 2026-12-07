# Nathan Allen
# Final Project
# FLEE!
# Use Enter to end turn, U to Undo (The buttons were scrapped)


import pygame
import sys
import time
import random

pygame.init()

TILE_SIZE = 48
MAP_WIDTH = 10
MAP_HEIGHT = 10
WINDOW_WIDTH = int(TILE_SIZE * MAP_WIDTH * 1.5)
WINDOW_HEIGHT = int(TILE_SIZE * MAP_HEIGHT * 1.5 + 100)  # The +100 is for space for a GUI
PLAYER_HEALTH = 3 # Choose how much health you have
NUM_ENEMIES = 3 # Choose how many enemies you want
WHITE = (255, 255, 255)
GRAY = (180, 180, 180)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Flee!")

# Set up GUI elements, End Turn and Undo buttons were scrapped for Return Key and U key
font = pygame.font.Font(None, 30)
end_turn_button = pygame.Rect(10, WINDOW_HEIGHT - 100, 120, 40)
undo_button = pygame.Rect(140, WINDOW_HEIGHT - 100, 120, 40)
health_bar = pygame.Rect(270, WINDOW_HEIGHT - 100, 150, 40)
turn_counter_box = pygame.Rect(430, WINDOW_HEIGHT - 100, 120, 40)
chat_box = pygame.Rect(570, WINDOW_HEIGHT - 100, WINDOW_WIDTH - 580, 40)

# Set up player and win condition positions
player_pos = (0, 0)  # Top left corner
prev_player_pos = player_pos
win_pos = (MAP_WIDTH - 1, MAP_HEIGHT - 1)  # Bottom right corner


has_moved = False
win = False
lose = False
turn_counter = 1

# Function to reset the player position to the previous position (For use with the Undo button)
def reset_player_position():
    global player_pos, prev_player_pos
    player_pos = prev_player_pos

# Function to handle player taking damage
def take_damage():
    global PLAYER_HEALTH, lose
    PLAYER_HEALTH -= 1
    if PLAYER_HEALTH <= 0:
        lose = True


def place_enemies(): # Function to place enemies randomly on the board
    enemies = []
    while len(enemies) < NUM_ENEMIES:
        enemy_x = random.randint(0, MAP_WIDTH - 1)
        enemy_y = random.randint(0, MAP_HEIGHT - 1)
        if (enemy_x, enemy_y) != player_pos and (enemy_x, enemy_y) not in enemies:
            enemies.append((enemy_x, enemy_y))
    return enemies

def move_enemies(): # Move function for enemies
    global player_pos
    for i in range(len(enemies)):
        enemy_x, enemy_y = enemies[i]
        dx = player_pos[0] - enemy_x
        dy = player_pos[1] - enemy_y
        if random.random() < 0.25:  # 25% chance of moving towards the player, you can make it anything you want
            if abs(dx) > abs(dy):
                new_x = enemy_x + (1 if dx > 0 else -1)
                if 0 <= new_x < MAP_WIDTH:
                    enemy_x = new_x
            else:
                new_y = enemy_y + (1 if dy > 0 else -1)
                if 0 <= new_y < MAP_HEIGHT:
                    enemy_y = new_y
        else:
            # Random movement
            direction = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
            new_x = enemy_x + direction[0]
            new_y = enemy_y + direction[1]
            if 0 <= new_x < MAP_WIDTH and 0 <= new_y < MAP_HEIGHT:  # Ensures enemies stay within grid boundaries
                enemy_x = new_x
                enemy_y = new_y
        # Check if enemy touches player
        if (enemy_x, enemy_y) == player_pos: # Player takes damage, is told they took damage, and are pushed one block north.
            take_damage()
            player_pos = (player_pos[0], player_pos[1] - 1)
            screen.fill(WHITE)
            ouch_text = font.render("Ouch! -1 Health", True, RED)
            ouch_text_rect = ouch_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            screen.blit(ouch_text, ouch_text_rect)
            pygame.display.flip()
            time.sleep(2)
        enemies[i] = (enemy_x, enemy_y)

# Get initial enemy positions
enemies = place_enemies()

# Core game code
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                if not has_moved:
                    mouse_x, mouse_y = event.pos
                    clicked_tile_x = mouse_x // int(TILE_SIZE * 1.5)
                    clicked_tile_y = mouse_y // int(TILE_SIZE * 1.5)
                    # Check if player clicked on an adjacent tile to move
                    if abs(clicked_tile_x - player_pos[0]) + abs(clicked_tile_y - player_pos[1]) == 1:
                        prev_player_pos = player_pos  # Saves the previous position for use in Undo
                        player_pos = (clicked_tile_x, clicked_tile_y)
                        has_moved = True

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:  # Press ENTER to End Turn
                has_moved = False  # Allows you to move again
                turn_counter += 1  # Increment turn counter
                move_enemies()  # Move enemies after the player's turn

            elif event.key == pygame.K_u:  # Press U to UNDO your movement
                reset_player_position()
                has_moved = False

            elif event.key == pygame.K_k:  # A test button I purposely left to check if health values are working.
                take_damage()

    # Position Check
    if player_pos == win_pos:
        win = True

    # Health Check
    if PLAYER_HEALTH <= 0:
        lose = True

    screen.fill(WHITE)

    # Grid map
    for x in range(MAP_WIDTH):
        for y in range(MAP_HEIGHT):
            tile_rect = pygame.Rect(x * int(TILE_SIZE * 1.5), y * int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5))
            pygame.draw.rect(screen, GRAY, tile_rect)
            pygame.draw.rect(screen, BLACK, tile_rect, 2)

    # Visualizing Player, enemies, and win goal
    player_rect = pygame.Rect(player_pos[0] * int(TILE_SIZE * 1.5), player_pos[1] * int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5))
    pygame.draw.rect(screen, BLUE, player_rect)
    pygame.draw.rect(screen, BLACK, player_rect, 2)
    # Add text "Player" to the player rectangle
    player_text = font.render("Player", True, WHITE)
    text_rect = player_text.get_rect(center=player_rect.center)
    screen.blit(player_text, text_rect)

    win_rect = pygame.Rect(win_pos[0] * int(TILE_SIZE * 1.5), win_pos[1] * int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5))
    pygame.draw.rect(screen, GREEN, win_rect)
    pygame.draw.rect(screen, BLACK, win_rect, 2)

    for enemy in enemies:
        enemy_rect = pygame.Rect(enemy[0] * int(TILE_SIZE * 1.5), enemy[1] * int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5), int(TILE_SIZE * 1.5))
        pygame.draw.rect(screen, RED, enemy_rect)
        pygame.draw.rect(screen, BLACK, enemy_rect, 2)

    # Making the GUI look nicer
    pygame.draw.rect(screen, GRAY, end_turn_button)
    pygame.draw.rect(screen, BLACK, end_turn_button, 2)
    pygame.draw.rect(screen, GRAY, undo_button)
    pygame.draw.rect(screen, BLACK, undo_button, 2)
    pygame.draw.rect(screen, GRAY, health_bar)
    pygame.draw.rect(screen, BLACK, health_bar, 2)
    pygame.draw.rect(screen, GRAY, turn_counter_box)
    pygame.draw.rect(screen, BLACK, turn_counter_box, 2)
    pygame.draw.rect(screen, GRAY, chat_box)
    pygame.draw.rect(screen, BLACK, chat_box, 2)  # Add border

    # GUI text
    end_turn_text = font.render("End Turn", True, BLACK)
    screen.blit(end_turn_text, (20, WINDOW_HEIGHT - 90))

    undo_text = font.render("Undo", True, BLACK)
    screen.blit(undo_text, (160, WINDOW_HEIGHT - 90))

    health_text = font.render(f"Health: {PLAYER_HEALTH}", True, BLACK)
    screen.blit(health_text, (280, WINDOW_HEIGHT - 90))

    turn_counter_text = font.render(f"Turn: {turn_counter}", True, BLACK)
    screen.blit(turn_counter_text, (440, WINDOW_HEIGHT - 90))

    # You Win
    if win:
        win_text = font.render("You win!", True, RED)
        win_text_rect = win_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        screen.blit(win_text, win_text_rect)
        # Set timer to close the program after 5 seconds
        pygame.display.flip()
        time.sleep(5)
        running = False

    # You Lose
    if lose:
        lose_text = font.render("You lose!", True, RED)
        lose_text_rect = lose_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        screen.blit(lose_text, lose_text_rect)
        # Set timer to close the program after 5 seconds
        pygame.display.flip()
        time.sleep(5)
        running = False

    pygame.display.flip()

pygame.quit()
sys.exit()
