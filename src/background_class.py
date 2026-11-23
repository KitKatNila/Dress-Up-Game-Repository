class Background:
    def __init__(self, pos, img):
        self.pos= pos
        self.img = img

    def fill(self, screen):
        screen.blit(self.img, self.pos)