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



    img = pygame.image.load("enemy-clean.png")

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
font=pygame.font.Font("Comic sans MS",34)
textX=10
textY=10

over_font=pygame.font.Font("freesanbold.tff",44)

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



