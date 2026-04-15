import pygame

class Buttons:
    """ for anything clickable """
    def __init__(self):
        self.btn_names_obs: dict[str, pygame.Surface] = {}
        self.btn_pos: dict[str, tuple[int, int]] = {}
        self.mouse_pos: tuple[int, int] = ()
        self.clicked = []

    def detect_clicks(self) -> list[str]:
        self.clicked = [] # initialize
        for name, obj, pos in zip(self.btn_names_obs.keys(), self.btn_names_obs.values(), self.btn_pos.values()):
            if not obj.get_rect(topleft=pos).collidepoint(self.mouse_pos): continue
            self.clicked.append(name) # add btn name to list if btn clicked
        return self.clicked
b = Buttons()