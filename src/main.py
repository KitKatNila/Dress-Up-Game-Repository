import pygame

from src.closet_class import Closet
from src.clothes_class import Clothes
from src.background_class import Background
from src.doll_class import Doll
from src.setting import screen_height, screen_width, FPS
from src.colors import *
from src.closet_class import Closet


pygame.init()

clock = pygame.time.Clock()

screen = pygame.display.set_mode((screen_width, screen_height))

closet_panel = pygame.image.load("images/closet_ai/closet_1.png")
closet_panel = pygame.transform.scale(closet_panel, (700, 675))
closet = Closet((475, 10), closet_panel, [])

skin2_image = pygame.image.load("images/body/skin_2.jpeg")
skin2_image = pygame.transform.scale(skin2_image, (200, 200))
doll = Doll((250,300), skin2_image)

background1_image = pygame.image.load("images/backgrounds/background1.png")
background1_scale = pygame.transform.scale(background1_image, (screen_width, screen_height))
background1 = Background((0,0), background1_scale)

top_1_image = pygame.image.load("images/clothes_ai/top_1.png")
top_1_image = pygame.transform.scale(top_1_image, (135, 105))
top_1_object = Clothes((640, 165), top_1_image)

bottom_1_image = pygame.image.load("images/clothes_ai/bottom_1.png")
bottom_1_image = pygame.transform.scale(bottom_1_image, (140, 100))
bottom_1_object = Clothes((640, 320), bottom_1_image)

socks_1_image = pygame.image.load("images/clothes_ai/socks_1.png")
socks_1_image = pygame.transform.scale(socks_1_image, (125, 100))
socks_1_object = Clothes((650, 475), socks_1_image)

closet_1_image = pygame.image.load("images/closet_ai/closet_1.png")
closet_1_image = pygame.transform.scale(closet_1_image, (700, 675))
closet_1_object = Closet((475, 10), closet_1_image, [])


running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    background1.fill(screen)

    closet.draw_on(screen)
    
    closet_1_object.draw_on(screen)

    top_1_object.draw_on(screen)
    bottom_1_object.draw_on(screen)
    socks_1_object.draw_on(screen)


    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
