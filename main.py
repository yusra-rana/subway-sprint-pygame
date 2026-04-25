import pygame
import sys
import random

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Subway Runner Mini")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Load images
player_img = pygame.image.load("player.png")
player_img = pygame.transform.scale(player_img, (50, 50))

obstacle_img = pygame.image.load("obstacle.png")
obstacle_img = pygame.transform.scale(obstacle_img, (40, 60))

coin_img = pygame.image.load("coin.png")
coin_img = pygame.transform.scale(coin_img, (30, 30))

# Sounds
jump_sound = pygame.mixer.Sound("jump.wav.mp3")
#coin_sound = pygame.mixer.Sound("coin.wav")

# Player
player = player_img.get_rect(midbottom=(100, 350))
player_gravity = 0

# Game variables
obstacles = []
coins = []
score = 0
high_score = 0
speed = 6
game_active = True

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player.bottom >= 350:
                    player_gravity = -18
                    jump_sound.play()
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_active = True
                    obstacles.clear()
                    coins.clear()
                    score = 0
                    speed = 6
                    player.y = 300

    if game_active:

        # Gravity
        player_gravity += 1
        player.y += player_gravity
        if player.bottom >= 350:
            player.bottom = 350

        # Spawn obstacles
        if random.randint(1, 60) == 1:
            obstacles.append(obstacle_img.get_rect(midbottom=(800, 350)))

        # Spawn coins
        if random.randint(1, 80) == 1:
            coins.append(coin_img.get_rect(center=(800, random.randint(200, 300))))

        # Move obstacles
        for obs in obstacles:
            obs.x -= speed

        obstacles = [obs for obs in obstacles if obs.x > -50]

        # Move coins
        for coin in coins:
            coin.x -= speed

        coins = [coin for coin in coins if coin.x > -50]

        # Collision detection
        for obs in obstacles:
            if player.colliderect(obs):
                game_active = False
                if score > high_score:
                    high_score = score

        # Coin collection
        for coin in coins[:]:
            if player.colliderect(coin):
                coins.remove(coin)
                score += 10
               # coin_sound.play()

        # Increase difficulty
        speed += 0.002
        score += 1

        # Draw background
        screen.fill((135, 206, 235))
        pygame.draw.rect(screen, (50, 50, 50), (0, 350, WIDTH, 50))

        # Draw player
        screen.blit(player_img, player)

        # Draw obstacles
        for obs in obstacles:
            screen.blit(obstacle_img, obs)

        # Draw coins
        for coin in coins:
            screen.blit(coin_img, coin)

        # Score display
        score_text = font.render(f"Score: {score}", True, (0, 0, 0))
        high_text = font.render(f"High: {high_score}", True, (0, 0, 0))

        screen.blit(score_text, (10, 10))
        screen.blit(high_text, (10, 40))

    else:
        screen.fill((0, 0, 0))
        game_over = font.render("Game Over", True, (255, 255, 255))
        restart = font.render("Press SPACE to Restart", True, (255, 255, 255))

        screen.blit(game_over, (320, 150))
        screen.blit(restart, (250, 200))

    pygame.display.update()
    clock.tick(60)