'''Module with closet class implementation.'''


class Closet:
    """Class to imitate closet in game."""

    def __init__(self, pos, img, clothes): # pos , img, clothes
        """Initialize start data of object

        args:
            pos: position of sprite using (x, y) coordinates;
            img: image of sprite;
            clothes: list of clothes.
        
        """
        self.pos= pos
        self.img = img
        self.clothes = clothes

    def draw_on(self, screen):
        screen.blit(self.img, self.pos)

    def clothes_available(self, clothes):
        pass