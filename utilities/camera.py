import pygame

class Camera:
    def __init__(self, screen_width, screen_height):
        self.offset = pygame.Vector2(0, 0)
        self.screen_width = screen_width
        self.screen_height = screen_height

    def follow(self, target):
        """Center the camera on the target (like the entities)."""
        self.offset.x = target.rect.centerx - self.screen_width // 2
        self.offset.y = target.rect.centery - self.screen_height // 2

    def apply(self, rect):
        """Apply the camera offset to an object’s rect."""
        return rect.move(-self.offset.x, -self.offset.y)