class Closet:
    def __init__(self, pos, img, clothes):
        self.pos= pos
        self.img = img
        self.clothes = clothes

    def draw_on(self, screen):
        screen.blit(self.img, self.pos)

    def clothes_available(self, clothes):
        pass