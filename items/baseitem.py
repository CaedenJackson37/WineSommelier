import pygame
import os

class BaseItem(pygame.sprite.Sprite):

    #List for items with collision
    all_items = []

    def __init__(self, base_path, image_name, start_pos=(0,0)):
        super().__init__()
        image_path = os.path.join(base_path, "assets", image_name)
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect(topleft=start_pos)
        BaseItem.all_items.append(self) #Adds Items to Collision List

    def destroy(self):
        if self in BaseItem.all_items:
            BaseItem.all_items.remove(self)

    @classmethod
    def get_all_items(cls):
        return cls.all_items
