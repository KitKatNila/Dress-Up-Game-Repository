import pygame

pygame.init() # Initialized all the pygame functionallity \

clock = pygame.time.Clock() # FPS - frames per second
FPS = 60

screen_width = 1000
screen_height = 800
LIGHT_PINK = (255, 182, 193)
BLACK = (0, 0, 0)
BLUE = (20,30,200)
ACTIVE_COLOR = BLACK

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

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_rect.collidepoint(event.pos):
                if ACTIVE_COLOR == BLACK:
                    ACTIVE_COLOR = BLUE
                else: ACTIVE_COLOR = BLACK
            


        

    button_rect = pygame.Rect(10, 10, 200, 200)

    screen.fill(LIGHT_PINK)
    pygame.draw.rect(screen, ACTIVE_COLOR, button_rect) # (x, y, width, height)

    screen.blit(Unicorn_scale, (100, 100)) # (x, y) - tuple

    pygame.display.update()
    clock.tick(FPS) # 60 FPS

pygame.quit()