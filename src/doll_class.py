import pygame

class Doll:
    def __init__(self, pos, img):
        self.pos = pos
        self.img = img

    def draw_on(self, screen):
        screen.blit(self.img, self.pos)