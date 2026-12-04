import pygame
import random

Screen_width, Screen_height = 500 , 500
movementspeed=8
font_size=41

pygame.init()

image=pygame.transform.scale(pygame.image.load("mountain 24.jpg"),(Screen_width,Screen_height))
font=pygame.font.SysFont("Times New Roman", font_size)

class Sprite (pygame.sprite.Sprite):

    def __init__(self,color,height,width):

        super().__init__()

        self.image=pygame.Surface([width,height])

        self.image.fill(pygame.Color('lightgreen'))

        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,height))

        self.rect = self.image.get_rect()

    def move(self,x_change,y_change):
        self.rect.x=max(min(self.rect.x + x_change,Screen_width-self.rect.width),0)

        self.rect.y=max(min(self.rect.y + y_change,Screen_height-self.rect.height),0)
        
screen=pygame.display.set_mode((Screen_width,Screen_height))

pygame.display.set_caption("Pet collection food game")

all_sprites=pygame.sprite.Group()

Sprite1=Sprite(pygame.Color('white'),30,30)

Sprite1.rect.x,Sprite1.rect.y=random.randint(0,Screen_width-Sprite1.rect.width), random.randint(0,Screen_height- Sprite1.rect.height)

all_sprites.add(Sprite1)

Sprite2=Sprite(pygame.Color('red'),30,30)

Sprite2.rect.x,Sprite2.rect.y=random.randint(0,Screen_width-Sprite2.rect.width), random.randint(0,Screen_height- Sprite2.rect.height)

all_sprites.add(Sprite2)

running, won = True, False
clock=pygame.time.Clock()


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running= False

    if not won:
        keys=pygame.key.get_pressed()
        x_change=(keys[pygame.K_RIGHT]- keys[pygame.K_LEFT])*movementspeed

        y_change = (keys[pygame.K_DOWN]- keys[pygame.K_UP])*movementspeed

        Sprite1.move(x_change,y_change)

        if Sprite1.rect.colliderect(Sprite2.rect):
            all_sprites.remove(Sprite2)
            won=True


    screen.blit(image,(0,0))
    all_sprites.draw(screen)


    if won:
        win_text=font.render("You win! The pet has been fed", True, pygame.Color('darkblue'))

        screen.blit(win_text,((Screen_width-win_text.get_width()) // 2,( Screen_height-win_text.get_height()) // 2) )

    pygame.display.flip()
    clock.tick(100)

pygame.quit()
        