import pygame

pygame.init() # Initialized all the pygame functionallity \

clock = pygame.time.Clock() # FPS - frames per second
FPS = 60

screen_width = 1500
screen_height = 2000
LIGHT_PINK = (255, 182, 193)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((screen_width, screen_height)) # (100, 100) - tuple
Unicorn = pygame.image.load("Unicorn.png")
Unicorn_scale = pygame.transform.scale(Unicorn, (200, 200)) # (width, height) - tuple

running = True
while running: #game cycle
    # part to handle events
    events = pygame.event.get() # events - list of events [1, 5, 2]
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    screen.fill(LIGHT_PINK)
    pygame.draw.rect(screen, BLACK, (500,300, 200, 100)) # (x, y, width, height)

    screen.blit(Unicorn_scale, (100, 100)) # (x, y) - tuple

    pygame.display.update()
    clock.tick(FPS) # 60 FPS

pygame.quit()