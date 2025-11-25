import pygame

MOVE_KEYS = {
    pygame.K_w: (0, -1),
    pygame.K_s: (0, 1),
    pygame.K_a: (-1, 0),
    pygame.K_d: (1, 0)
}

# Hotbar keys
HOTBAR_KEYS = {
    pygame.K_1: 0,
    pygame.K_2: 1,
    pygame.K_3: 2,
    pygame.K_4: 3,
    pygame.K_5: 4,
    pygame.K_6: 5,
    pygame.K_7: 6
}

class Controls:
    def __init__(self):
        self.move_x = 0
        self.move_y = 0
        self.hotbar_slot = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in MOVE_KEYS:
                dx, dy = MOVE_KEYS[event.key]
                self.move_x += dx
                self.move_y += dy
            elif event.key in HOTBAR_KEYS:
                self.hotbar_slot = HOTBAR_KEYS[event.key]

        elif event.type == pygame.KEYUP:
            if event.key in MOVE_KEYS:
                dx, dy = MOVE_KEYS[event.key]
                self.move_x -= dx
                self.move_y -= dy

    def get_movement(self):
        return self.move_x, self.move_y

    def get_hotbar_slot(self):
        return self.hotbar_slot