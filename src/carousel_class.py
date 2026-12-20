"""A clipped row controlled by the wardrobe's arrows."""

import pygame


class Carousel:
    VISIBLE_ITEMS = 3
    ANIMATION_SECONDS = 0.25

    def __init__(self, images, viewport, left_button, right_button):
        self.viewport = pygame.Rect(viewport)
        self.left_button = pygame.Rect(left_button)
        self.right_button = pygame.Rect(right_button)
        self.slot_width = self.viewport.width / self.VISIBLE_ITEMS
        self.last_index = max(0, len(images) - self.VISIBLE_ITEMS)
        self.index = 0
        self.offset = 0.0
        self._start_offset = 0.0
        self._elapsed = self.ANIMATION_SECONDS
        self.images = []
        item_box = pygame.Rect(0, 0, self.slot_width - 12, self.viewport.height - 16)
        for image in images:
            size = image.get_rect().fit(item_box).size
            self.images.append(pygame.transform.smoothscale(image, size))

    def handle_event(self, event):
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        direction = 0
        if self.left_button.collidepoint(event.pos):
            direction = -1
        elif self.right_button.collidepoint(event.pos):
            direction = 1
        target = max(0, min(self.index + direction, self.last_index))
        if target != self.index:
            self._start_offset = self.offset
            self.index = target
            self._elapsed = 0.0

    def update(self, dt):
        self._elapsed = min(self.ANIMATION_SECONDS, self._elapsed + dt)
        progress = self._elapsed / self.ANIMATION_SECONDS
        eased = progress * progress * (3 - 2 * progress)
        self.offset = self._start_offset + (self.index - self._start_offset) * eased

    def draw_on(self, screen):
        previous_clip = screen.get_clip()
        screen.set_clip(previous_clip.clip(self.viewport))
        try:
            for index, image in enumerate(self.images):
                center = (
                    round(self.viewport.left + (index - self.offset + 0.5) * self.slot_width),
                    self.viewport.centery,
                )
                screen.blit(image, image.get_rect(center=center))
        finally:
            screen.set_clip(previous_clip)
