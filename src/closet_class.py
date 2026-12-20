"""Wardrobe artwork with three independently scrolling rows."""

import pygame

from src.carousel_class import Carousel


class Closet:
    def __init__(self, pos, img, clothes):
        """Accept three lists of image surfaces: tops, bottoms and accessories."""
        self.pos = pos
        self.img = img
        self.clothes = clothes
        self.rows = []
        # Coordinates refer to the original 1199 x 1312 wardrobe artwork.
        for images, top in zip(clothes, (270, 575, 880)):
            self.rows.append(Carousel(
                images,
                self._screen_rect(305, top, 710, 245),
                self._screen_rect(230, top + 75, 65, 110),
                self._screen_rect(1025, top + 75, 70, 110),
            ))

    def _screen_rect(self, x, y, width, height):
        scale_x = self.img.get_width() / 1199
        scale_y = self.img.get_height() / 1312
        return pygame.Rect(
            round(self.pos[0] + x * scale_x),
            round(self.pos[1] + y * scale_y),
            round(width * scale_x),
            round(height * scale_y),
        )

    def handle_event(self, event):
        for row in self.rows:
            row.handle_event(event)

    def update(self, dt):
        for row in self.rows:
            row.update(dt)

    def draw_on(self, screen):
        screen.blit(self.img, self.pos)
        for row in self.rows:
            row.draw_on(screen)
