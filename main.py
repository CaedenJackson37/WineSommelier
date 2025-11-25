import pygame
import os
from utilities.camera import Camera
from entities.player import Player
from items.fermentationTank import FermentationTank
from items.baseitem import BaseItem
from utilities.inventory import Inventory
from items.grapes import Grapes
from items.sprucetree import SpruceTree
from items.axe import Axe

# ---------------------------
# Initialize Pygame
# ---------------------------
pygame.init()

# Window setup
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Wine Sommelier")
clock = pygame.time.Clock()

# Base path for assets
base_path = os.path.dirname(__file__)

# ---------------------------
# Create Inventory
# ---------------------------
inv = Inventory(size=7)

# ---------------------------
# Load Map (PNG)
# ---------------------------
map_surface = pygame.image.load(os.path.join(base_path, "assets", "map.jpg")).convert()

# ---------------------------
# Initialize entities and camera
# ---------------------------
player = Player(base_path, start_pos=(100, 100))
fermentation_tank = FermentationTank(base_path, start_pos=(200, 100))
spruce_tree = SpruceTree(base_path, start_pos=(300, 200))
camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)

# Add items to BaseItem list for click/collision
BaseItem.all_items = [fermentation_tank, spruce_tree]

# ---------------------------
# TEST: Add items to Inventory
# ---------------------------
grape_item = Grapes(base_path)
inv.add_item({
    "name": grape_item.name,
    "count": 2,
    "icon": grape_item.image
})

axe = Axe(base_path)
inv.add_item({
    "name": axe.name,
    "count": 1,
    "icon": axe.image,
    "object": axe
})

# ---------------------------
# Game loop
# ---------------------------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        player.handle_event(event)

        # Handle left click input for items in BaseItem list
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = pygame.mouse.get_pos()
            for item in BaseItem.get_all_items():
                if hasattr(item, "handle_click"):  # Checks if Item has Handle Click Method
                    item.handle_click(
                        mouse_pos,
                        inv,
                        player.controls.get_hotbar_slot(),
                        camera
                    )

    # ---------------------------
    # Update Placeable Items
    # ---------------------------
    items = BaseItem.get_all_items()
    for item in items[:]:  # Update all items in copy of list
        item.update(inv, pygame.time.get_ticks())

    # Update player
    player.update(items)

    # ---------------------------
    # Update camera to follow player
    # ---------------------------
    camera.follow(player)

    # ---------------------------
    # Draw background with offset
    # ---------------------------
    screen.blit(map_surface, (-camera.offset.x, -camera.offset.y))

    # ---------------------------
    # Draw entities with camera offset
    # ---------------------------
    for item in items:
        screen.blit(item.image, camera.apply(item.rect))

    screen.blit(player.image, camera.apply(player.rect))  # Draw Player

    # ---------------------------
    # Draw Inventory
    # ---------------------------
    selected_slot = player.controls.get_hotbar_slot()
    inv.draw_inventory(screen, x=230, y=380, selected_slot=selected_slot)  # Draw Hotbar

    # ---------------------------
    # Update display and FPS
    # ---------------------------
    pygame.display.flip()
    clock.tick(60)

pygame.quit()