class Clothes:
    def __init__(self, pos, img, clothes_type):
        self.pos = pos
        self.img = img
        self.clothes_type = clothes_type

    def draw_on(self, screen):
        screen.blit(self.img, self.pos)