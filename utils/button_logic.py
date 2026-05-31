""" has Buttons class which helps manage buttons. declare instance for use e.g. b """

import pygame
from assets.aes_objs import body_font
import assets.aesthetic_vals as aes
from utils.coord_calc import get_center

class Buttons:
    """ 
    for anything clickable. 
    has dict bno with button names and corresponding button objects. 
    can use functions to modify them in instance 
    """

    def __init__(self):
        # btn labels and objs | button name, object
        self.bno: dict[str, pygame.Surface] = {} 
        self.btn_pos: dict[str, tuple[int, int]] = {}

    def detect_clicks(self, mouse_pos: tuple[int,int]) -> list[str]:
        """ return a list of the labels of the btns clicked according to n in bno_d """
        clicked = [] # initialize
        for name, obj, pos in zip(self.bno.keys(), self.bno.values(), self.btn_pos.values()):
            if not obj.get_rect(topleft=pos).collidepoint(mouse_pos): continue
            clicked.append(name) # add btn name to list if btn clicked
        return clicked
    
    def add_btn(self, btn_label: str, gvn_size: tuple[int,int]) -> None:
        """ add btn to bno_d with empty surface of gvn dimensions """
        self.bno[btn_label] = pygame.Surface(gvn_size)

    def pos_set(self, *args) -> None:
        """ sync btn_pos dict with bno_d by passing all btn positions """
        for gvn_label, gvn_pos in zip(self.bno.keys(), args):
            self.btn_pos[gvn_label] = gvn_pos

    def rem_btns_all(self) -> None:
        """ remove literally all buttons in bno_d """
        self.bno.clear()

    def label_btn(
            self, btn_label:str, 
            text_label: str =None,
            btn_bg_col: tuple[int,int,int] =None,
            font_col: tuple[int,int,int] =None
        ) -> None:
        """ blit the given text label onto button """

        font_col = font_col or aes.colours["text"]
        text_img = body_font.render(text_label or btn_label, True, font_col)
        
        gvn_btn: pygame.Surface = self.bno[btn_label] # reference
        gvn_btn.fill(btn_bg_col or aes.colours["30%"])
        self.bno[btn_label].blit(text_img, get_center(gvn_btn, text_img))