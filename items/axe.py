import pygame
import os
class Axe():
    def __init__(self, base_path, start_pos=(0,0)):
        image_path = os.path.join(base_path, "assets", "Axe.png")
        self.image = pygame.image.load(image_path).convert_alpha()
        self.base_path = base_path
        self.name = "Axe"
        self.damage_value = 3

    def damage(self):
        return self.damage_value

    def update(self, inventory, current_time=None):
        pass