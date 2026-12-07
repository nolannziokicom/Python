import math
import random
import pygame


Screen_width , Screen_height=600,600
player_start_x=370
player_start_y=380
enemy_start_y_min=50
enemy_start_y_max=150
enemy_speed_x=2
enemy_speed_y=20
bullet_speed_y=10


player_width=48
player_height=48

enemy_width , enemy_height = 48, 48
collision_distance=25

pygame.init()

screen=pygame.display.set_mode((Screen_width,Screen_height))

pygame.display.set_caption("Fire invaders")

icon=pygame.image.load("elemental.jpg")

pygame.display.set_icon(icon)

clock=pygame.time.Clock()

background= pygame.image.load("desert.jpg")

playerimg=pygame.image.load("water wade.jpg")


playerImg = pygame.transform.scale(playerimg, (player_width,player_height))

playerX = player_start_x

playerY = player_start_y

playerX_change = 0



enemyImg = []

enemyX = []

enemyY = []

enemyX_change = []

enemyY_change = []

num_of_enemies = 6



for i in range(num_of_enemies):



    img = pygame.image.load("fireee.jpg")

    img = pygame.transform.scale(img, (enemy_width, enemy_height)) 

    enemyImg.append(img)

    enemyX.append(random.randint(0, Screen_width - enemy_width))

    enemyY.append(random.randint(enemy_start_y_min,enemy_start_y_max))

    enemyX_change.append(enemy_speed_x)

    enemyY_change.append(enemy_speed_y)

bulletimg=pygame.image.load("waterball.jpg")
bulletimg=pygame.transform.scale(bulletimg,(12,24))


bulletx=0
bulletY=player_start_y
bulletX_change=0
bulletY_change=bullet_speed_y
bulletstate="ready"


score_value=0
font=pygame.font.Font("freesansbold.tff",34)
textX=10
textY=10

over_font=pygame.font.Font("freesansbold.tff",44)

def show_score(x,y):
    score=font.render("Score: " + str(score_value), True,(0,0,125))
    screen.blit(score,(x,y))


def game_over_text():
    overtext=over_font.render("Game over " + str(score_value), True,(0,0,125))
    screen.blit(overtext,(200,250))

def player(x,y):
    screen.blit(playerImg,(x,y))

def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))

def firebullet(x,y):
    global bullet_state
    bullet_state="shoot"
    screen.blit(bulletimg,(x+16,y+10))

def iscollision(enemyX,enemyY,bulletX,bulletY):
    distance=math.sqrt((enemyX-bulletX)**2 + (enemyY-bulletY)** 2)
    return distance < collision_distance


running=True

while running:
    screen.fill((0,0,0))
    screen.blit(background(0,0))

    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            running=False
        if event.type ==pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change=-5
            if event.key == pygame.K_RIGHT:
                playerX_change= 5

            if event.key == pygame.K_SPACE and bullet_state=='ready':
                bulletx=playerX
                bulletY=player_start_y
                firebullet(bulletx,bulletY)

        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT,pygame.K_RIGHT]:
            playerX_change=0

    playerX += playerX_change

    playerX= max (0,min(playerX,Screen_width - player_width))

    for i in range(num_of_enemies):
        if enemyY[i] > 340:
            for j in range(num_of_enemies):
                enemyY[j]=2000
            game_over_text()
            break
        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0 or enemyX[i] >= Screen_width-enemy_width:
            enemyX_change *= -1
            enemyY[i]+= enemyY_change



        if iscollision(enemyX[i], bulletx,bulletY):
            score_value ==1
            bulletY=player_start_y
            bullet_state="ready"

            enemyX[i]=random.randint(0,Screen_width-enemy_width)
            enemyY[i]=random.randint(enemy_start_y_min,enemy_start_y_max)


        enemy(enemyX[i],enemyY[i],i)


    if bulletY <= 0:
        bulletY=player_start_y
        bullet_state="ready"
    elif bullet_state=="shoot":
        firebullet(bulletx,bulletY)
        bulletY-= bulletY_change

    player(playerX,playerY)
    show_score(textX,textY)

    pygame.display.update()

    clock.tick(300)





