import pygame

from src.background_class import Background
from src.doll_class import Doll
from src.setting import screen_height, screen_width, FPS
from src.colors import *

# def view()

pygame.init() # Initialized all the pygame functionallity \

clock = pygame.time.Clock() # FPS - frames per second

screen = pygame.display.set_mode((screen_width, screen_height)) # (100, 100) - tuple

skin2_image = pygame.image.load("images/body/skin_2.jpeg")
skin2_scale = pygame.transform.scale(skin2_image, (200, 200))
doll = Doll((250,300), skin2_scale)

background1_image = pygame.image.load("images/backgrounds/background1.png")
background1_scale = pygame.transform.scale(background1_image, (screen_width, screen_height))
background1 = Background((0,0), background1_scale)

running = True
while running: #game cycle
    # part to handle events
    events = pygame.event.get() # events - list of events [1, 5, 2]
    for event in events:
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_rect.collidepoint(event.pos):
                if ACTIVE_COLOR == BLACK:
                    ACTIVE_COLOR = BLUE
                else: ACTIVE_COLOR = BLACK

    button_rect = pygame.Rect(10, 10, 200, 200)

    background1.fill(screen)
    
    #pygame.draw.rect(screen, ACTIVE_COLOR, button_rect) # (x, y, width, height)

    #doll.draw_on(screen)

#    screen.blit(Unicorn_scale, (100, 100)) # (x, y) - tuple

    pygame.display.update()
    clock.tick(FPS) # 60 FPS

pygame.quit()