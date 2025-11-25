import pygame.time
from items.wine import Wine
from items.baseitem import BaseItem

class FermentationTank(BaseItem):
    def __init__(self, base_path, start_pos=(0,0)):
        super().__init__(base_path, "fermentationTank.png", start_pos)
        self.base_path = base_path
        self.max_stack = 64
        self.name = "Fermentation Tank"
        self.processing = None

    def update(self, inventory, current_time=None):
        if current_time is None:
            current_time = pygame.time.get_ticks()
        if self.processing:
            finish_time, output_item = self.processing
            if current_time >= finish_time:
                wine_item = output_item
                inventory.add_item({
                    "name": wine_item.name,
                    "count": 1,
                    "icon": wine_item.image
                })
                self.processing = None

    def handle_click(self, mouse_pos, inventory, selected_slot, camera):
        # Convert to world coordinates
        world_pos = (mouse_pos[0] + camera.offset.x, mouse_pos[1] + camera.offset.y) if camera else mouse_pos

        if self.rect.collidepoint(world_pos):
            slot = inventory.slots[selected_slot]
            if slot is None:
                print("No item in selected slot")
            elif slot["name"] != "Grapes":
                print("Selected slot is not Grapes")
            elif self.processing is not None:
                print("Tank is already processing")
            else:
                inventory.remove_item("Grapes", 2)
                finish_time = pygame.time.get_ticks() + 10_000
                self.processing = (finish_time, Wine(self.base_path))
                print("Started fermentation")