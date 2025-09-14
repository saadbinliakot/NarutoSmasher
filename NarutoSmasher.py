from unittest import result
import pygame
import random
import math


# Initialize the pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((1280, 720))

# Background
background = pygame.image.load('leafvillage.jpg')
background_image = pygame.transform.scale(background, (1280, 720))

# Title and Icon
pygame.display.set_caption("Naruto Smasher")
icon = pygame.image.load('naruto-png-icon-2.png')
pygame.display.set_icon(icon)

# Player
Img = pygame.image.load('pain.png')
playerImg = pygame.transform.scale(Img, (100, 60))
playerX = 590
playerY = 720
playerX_change = 0
playerY_change = 0

# Enemy
enemyIMG = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 8

for i in range(num_of_enemies):
    Img2 = pygame.image.load('narutokid.png')
    enemyIMG.append(pygame.transform.scale(Img2, (70, 70)))
    enemyX.append(random.randint(0, 1200))
    enemyY.append(random.randint(100, 150))
    enemyX_change.append(0.3)
    enemyY_change.append(50)

# Bullet
# Ready - You can't see the bullet on the screen
# Fire - The bullet is currently moving
Img3 = pygame.image.load('shuriken.png')
bulletImg = pygame.transform.scale(Img3, (30, 30))
bulletX = 0
bulletY = 720
bulletX_change = 0
bulletY_change = 1.5
bullet_state = "ready"

# Score

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)

textX = 1100
textY = 10

def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (255, 140, 0))
    screen.blit(score, (x, y))

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyIMG[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 35, y + 20))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX-bulletX, 2)) + (math.pow(enemyY-bulletY, 2)))
    if distance < 27:
        return True
    else:
        return False

# Game Loop
running = True
while running:
    # RGB - Red, Green, Blue
    screen.fill((255, 192, 203))

    # Background Image
    screen.blit(background_image, (0, 0))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # If keystroke is pressed check whether its right or left
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -0.8
            if event.key == pygame.K_RIGHT:
                playerX_change = 0.8
            if event.key == pygame.K_SPACE:
                if bullet_state is "ready":
                    # Get the current coordinate of the player
                    bulletX = playerX
                    fire_bullet(bulletX,bulletY)



        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT or event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                playerX_change = 0
                playerY_change = 0

    # Checking for boundaries of objects so it doesn't go out of bounds.

    playerX += playerX_change
    playerY += playerY_change

    if playerX <= 0:
        playerX = 0
    elif playerX >= 1200:
        playerX = 1200
    elif playerY <= 0:
        playerY = 0
    elif playerY >= 650:
        playerY = 650

    # Enemy Movement
    for i in range(num_of_enemies):
        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0:
            enemyX_change[i] = 0.3
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 1200:
            enemyX_change[i] = -0.3
            enemyY[i] += enemyY_change[i]

         # Collision
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            bulletY = 720
            bullet_state = "ready"
            score_value += 1
            print(score_value)
            enemyX[i] = random.randint(0, 1200)
            enemyY[i] = random.randint(100, 150)
        enemy(enemyX[i], enemyY[i], i)

    # Bullet Movement
    if bulletY <= 0:
        bulletY = 720
        bullet_state = "ready"
    if bullet_state is "fire":
        fire_bullet(bulletX,bulletY)
        bulletY -= bulletY_change



    player(playerX, playerY)
    show_score(textX, textY)
    enemy(enemyX[i], enemyY[i], i)

    pygame.display.update()
