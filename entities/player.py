import os
import pygame
from utilities.controls import Controls

class Player(pygame.sprite.Sprite):
    def __init__(self, base_path, start_pos=(0, 0), scale=0.7):
        super().__init__()
        # Load player image
        image_path = os.path.join(base_path, "assets", "player.png")
        self.original_image = pygame.image.load(image_path).convert_alpha()

        # Scale player sprite
        width = int(self.original_image.get_width() * scale)
        height = int(self.original_image.get_height() * scale)
        self.image = pygame.transform.scale(self.original_image, (width, height))
        self.rect = self.image.get_rect(topleft=start_pos)

        self.speed = 1  # Player movement speed
        self.controls = Controls()  # Handles input

    # Collision Detection
    def move_and_collide(self, dx, dy, items):
        # --- Move on X-axis ---
        self.rect.x += dx
        for item in items:
            if self.rect.colliderect(item.rect):
                if dx > 0:  # moving right
                    self.rect.right = item.rect.left
                elif dx < 0:  # moving left
                    self.rect.left = item.rect.right

        # --- Move on Y-axis ---
        self.rect.y += dy
        for item in items:
            if self.rect.colliderect(item.rect):
                if dy > 0:  # moving down
                    self.rect.bottom = item.rect.top
                elif dy < 0:  # moving up
                    self.rect.top = item.rect.bottom

    def handle_event(self, event):
        """Pass input events to Controls class."""
        self.controls.handle_event(event)

    def update(self, items):
        """Update player movement with collision."""
        dx, dy = self.controls.get_movement()
        if dx != 0 or dy != 0:
            self.move_and_collide(dx * self.speed, dy * self.speed, items)

    def draw(self, surface, camera=None):
        """Draw player on the screen, with optional camera offset."""
        if camera:
            surface.blit(self.image, camera.apply(self.rect))
        else:
            surface.blit(self.image, self.rect)