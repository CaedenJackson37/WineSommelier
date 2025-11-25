import pygame

SLOT_POSITIONS = [
    (20,160),
    (68, 160),
    (116, 160),
    (164, 160),
    (212, 160),
    (260, 160),
    (308, 160)
]

SLOT_SIZE = 16

class Inventory:
    def __init__(self, size=7):
        self.size = size
        self.slots = [None] * size

        self.original_img = pygame.image.load("assets/Hotbar.png").convert_alpha()

        scale_factor = 3
        self.scaled_slot = SLOT_SIZE * scale_factor  # stored as instance variable
        width = self.original_img.get_width() * scale_factor
        height = self.original_img.get_height() * scale_factor
        self.hotbar_img = pygame.transform.scale(self.original_img, (width, height))

    def add_item(self, item):
        """item = {name: str, 'count': int, 'icon': pygame.Surface, 'object': item.instance}"""

        for i in range(self.size):  # Try stacking
            if self.slots[i] is not None:
                if self.slots[i]["name"] == item["name"]:
                    self.slots[i]["count"] += item["count"]
                    return True

        for i in range(self.size):  # Put in empty slot
            if self.slots[i] is None:
                self.slots[i] = item
                return True

        return False  # Inventory full

    def remove_item(self, name, count=1):
        for i in range(self.size):
            if self.slots[i] and self.slots[i]["name"] == name:
                self.slots[i]["count"] -= count
                if self.slots[i]["count"] <= 0:
                    self.slots[i] = None
                return True
        return False  # Item not found

    def draw_inventory(self, screen, x=0, y=0, selected_slot=0):
        # --- Draw hotbar background first ---
        screen.blit(self.hotbar_img, (x, y))

        # --- Draw a darker overlay for the selected slot ---
        SLOT_OVERLAY_COLOR = (0, 0, 0, 100)  # semi-transparent black
        for i in range(len(self.slots)):
            if i == selected_slot:
                overlay = pygame.Surface((self.scaled_slot, self.scaled_slot), pygame.SRCALPHA)
                overlay.fill(SLOT_OVERLAY_COLOR)
                slot_pos = (x + SLOT_POSITIONS[i][0], y + SLOT_POSITIONS[i][1])
                screen.blit(overlay, slot_pos)

        # --- Draw icons on top of overlay ---
        for i, slot in enumerate(self.slots):
            if slot is not None:
                icon = slot["icon"]
                icon_pos = (x + SLOT_POSITIONS[i][0], y + SLOT_POSITIONS[i][1])
                screen.blit(icon, icon_pos)