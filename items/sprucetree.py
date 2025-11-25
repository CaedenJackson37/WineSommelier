from items.baseitem import BaseItem
from items.axe import Axe

class SpruceTree(BaseItem):
    def __init__(self, base_path, start_pos=(0,0)):
        super().__init__(base_path, "SpringSpruce.png", start_pos)
        self.base_path = base_path
        self.name = "Spruce Tree"
        self.health = 15

    def handle_click(self, mouse_pos, inventory, selected_slot, camera):
        # Convert to world coordinates
        world_pos = (mouse_pos[0] + camera.offset.x, mouse_pos[1] + camera.offset.y) if camera else mouse_pos

        if self.rect.collidepoint(world_pos):
            slot = inventory.slots[selected_slot]
            if slot and slot["name"] == "Axe":
                axe = slot["object"]
                dmg = axe.damage()
                self.health -= dmg
                print(f"Tree health: {self.health}")

    def update(self, inventory, current_time=None):
        if self.health <= 0:
            self.destroy()
            print("Tree Felled")