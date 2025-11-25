import os
import pygame

class Grapes:
    def __init__(self, base_path, start_pos=(0,0)):
        image_path = os.path.join(base_path, "assets", "purple_grape.png")
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect(topleft=start_pos)
        self.max_stack = 64
        self.name = "Grapes"