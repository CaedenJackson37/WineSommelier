import pygame
import os

class Wine():
    def __init__(self, base_path):
        self.max_stack = 64
        self.name = "Wine"
        image_path = os.path.join(base_path, "assets", "Wine.png")
        self.image = pygame.image.load(image_path).convert_alpha()

    def draw(self, surface, camera):
        surface.blit(self.image, camera.apply(self.rect))

