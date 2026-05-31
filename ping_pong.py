import pygame
import os
import time
from random import *
pygame.init()



class GameSprite:
    cache = {}

    def __init__(self, sprite_img, sprite_x, sprite_y, sprite_speed, width, height):
        super().__init__()
        if sprite_img not in GameSprite.cache:
            GameSprite.cache[sprite_img] = pygame.transform.scale(pygame.image.load(sprite_img), (width, height))
        self.image = GameSprite.cache[sprite_img]
        self.speed = sprite_speed
        self.rect = self.image.get_rect()
        self.rect.x = sprite_x
        self.rect.y = sprite_y
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def movement(self):
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_w]:
            self.rect.y -= self.speed
        if keys_pressed[pygame.K_s]:
            self.rect.y += self.speed

        if self.rect.y <= 0:
            self.rect.y += self.speed * 1.2
        if self.rect.y >= 500-self.rect.height:
            self.rect.y -= self.speed * 1.2

class Player2(GameSprite):
    def movement(self):
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys_pressed[pygame.K_DOWN]:
            self.rect.y += self.speed

        if self.rect.y <= 0:
            self.rect.y += self.speed * 1.2
        if self.rect.y >= 500-self.rect.height:
            self.rect.y -= self.speed * 1.2

class Ball(GameSprite):
    def __init__(self, sprite_img, sprite_x, sprite_y, sprite_speed, width, height, speed_x, speed_y):
        super().__init__(sprite_img, sprite_x, sprite_y, sprite_speed, width, height)
        self.speed_x = speed_x
        self.speed_y = speed_y
    def movement(self):
        global score_pl1
        global score_pl2
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.y <= 0:
            self.speed_y *= -1
        if self.rect.y >= (WINDOW_HEIGHT - self.rect.height):
            self.speed_y *= -1
        if self.rect.x >= (WINDOW_WIDTH - self.rect.width):
            self.speed_x *= -1
            score_pl1 += 1
        if self.rect.x <= 0:
            self.speed_x *= -1
            score_pl2 += 1

class Text():
    def __init__(self, x, y, width, heigth, fill_color):
        self.rect = pygame.Rect(x, y, width, heigth)
        self.fill_color = fill_color

    def draw(self, shift_x, shift_y):
        pygame.draw.rect(window, self.fill_color, self.rect)
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

    def set_text(self, text, fsize, text_color):
        self.image = pygame.font.Font(None, fsize).render(text, True, text_color)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(window, frame_color, self.rect, thickness)

    def collidepoint (self, x, y):
        return self.rect.collidepoint(x, y)

    def colliderect(self, rect):
        return self.rect.colliderect(rect)

def show_message(text, color):
    txt = Text(150,250,0,0,(0,0,0))
    txt.set_text(text, 50, color)
    start = time.time()
    while True:
        end = time.time()
        txt.draw(0,0)
        if end-start >= 2:
            exit()
        pygame.display.update()
        clock.tick(FPS)

WINDOW_WIDTH = 700
WINDOW_HEIGHT = 500
speeds = [-2,2,-3,3,-1,1,-4,4,-5,5]
xs = [300,310,320,330,340,350,360,370,380,390,400]
ys = [200,210,220,230,240,250,260,270,280,290,300]

window = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pygame.display.set_caption('Пинг-понг')

backgrounds = os.listdir('data/backgrounds')
fon = 'data/backgrounds/' + choice(backgrounds)
background = GameSprite(
    sprite_img=fon,
    sprite_x=0,
    sprite_y=0,
    sprite_speed=0,
    width=WINDOW_WIDTH,
    height=WINDOW_HEIGHT
)
play1 = Player(
    sprite_img='data/characters/char.png',
    sprite_x=30,
    sprite_y=0,
    sprite_speed=3,
    width=40,
    height=100
)
play2 = Player2(
    sprite_img='data/characters/char2.png',
    sprite_x=620,
    sprite_y=400,
    sprite_speed=3,
    width=40,
    height=100
)

balls = []
for i in range(100):
    ball = Ball(
        sprite_img='data/characters/ball.png',
        sprite_x=choice(xs),
        sprite_y=250,
        sprite_speed=2,
        width=30,
        height=30,
        speed_x=choice(speeds),
        speed_y=choice(speeds)
    )
    balls.append(ball)

text1 = Text(
    x=WINDOW_WIDTH/2-25,
    y=0,
    width=0,
    heigth=0,
    fill_color=0
)


clock = pygame.time.Clock()
FPS = 60
score_pl1 = 0
score_pl2 = 0
game = True
while game:
    text1.set_text(f'{score_pl1}:{score_pl2}', 50, (255,255,255))
    background.draw()
    play1.draw()
    play2.draw()
    for ball in balls:
        ball.draw()
        ball.movement()
        if pygame.sprite.collide_rect(play1, ball):
            ball.speed_x = abs(ball.speed_x)
        if pygame.sprite.collide_rect(play2, ball):
            ball.speed_x = -abs(ball.speed_x)
    text1.draw(0,0)
    
    play1.movement()
    play2.movement()
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False

    if score_pl1 > 100:
        show_message('Первый игрок выиграл!', (255,255,255))
    if score_pl2 > 100:
        show_message('Второй игрок выиграл!', (255,255,255))

    pygame.display.update()
    clock.tick(FPS)