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
