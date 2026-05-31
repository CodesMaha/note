""" intro has a title and buttons leading to other scenes """

import pygame
import assets.aesthetic_vals as aes
from assets.aes_objs import heading_font, subtext_font
from .scene_manager import Scene
from utils.button_logic import Buttons
from utils.coord_calc import *

# placeholder code for scene switching
from random import randint
blob = pygame.Surface((10,10))
blob.fill((200, 15, 0))

b = Buttons() # inst

class IntroScene(Scene):
    """ initial scn """
    def __init__(self):
        self.BG_W, self.BG_H = self.bg.size
        # initial screen has same dimensions as constant bg
        self.screen_w, self.screen_h = self.BG_W, self.BG_H    

        # buttons
        self.BTN_H = self.BG_H//10
        self.BTN_W = (self.BG_W//2) - (self.BG_W//8)
        self.BTN_MARGIN = self.BG_W//8 # gap between button and boundary
        self._clicked = []

    def btn_init(self) -> None:
        for label, i in zip(
            ("WriteNoteScene", "ReadNoteScene", "SettingsScene"),
            ("write note", "read note", "settings")
        ):
            b.add_btn(label, (self.BTN_W, self.BTN_H))
            b.label_btn(label, i) # actual label then text blitted

        # TODO: restate this math
        b.pos_set(
            (self.BTN_MARGIN+ (self.BG_W//4 - self.BTN_W)//2, (2* self.BG_H//4) - (self.BTN_H//2)),
            (self.BTN_MARGIN+ self.BG_W//2 + (self.BG_W//4 - self.BTN_W)//2, (2* self.BG_H//4) - (self.BTN_H//2)),
            ((self.BG_W - self.BTN_W)//2, (2.5* self.BG_H//4))
        )
    
    def bg_reset(self):
        """ fill bg with primary col """
        self.bg.fill(aes.colours["60%"]) # erase any content already blit

        # text
        text_img = heading_font.render(aes.TITLE, True, aes.colours["10%"])
        self.bg.blit(text_img, (get_center(self.bg, text_img)[0], self.BG_H//5))

        text_img = subtext_font.render("@ CodesMaha / MahaCodes", True, aes.colours["30%"])
        self.bg.blit(text_img, (get_center(self.bg, text_img)[0], (self.BG_H - text_img.height) - 8))

        # buttons
        for obj, pos in zip(b.bno.values(), b.btn_pos.values()):
            self.bg.blit(obj, pos)

        # for collision detection; get positions as according to screen
        for label, pos in b.btn_pos.items():
            b.btn_pos[label] = add_tuples(pos, get_center(self.screen, self.bg))

    def on_restart(self):
        b.rem_btns_all(); self.btn_init()
        self.bg_reset()
    
    def on_event(self, gvn_event):

        if gvn_event.type == pygame.VIDEORESIZE:
            self.screen.fill((0,0,0)) # erase literally all content
            self.screen_w, self.screen_h = gvn_event.size
            self.on_restart()

        if gvn_event.type == pygame.MOUSEBUTTONDOWN:
            # TODO: modify cursor state
            for i in b.detect_clicks(pygame.mouse.get_pos()):
                self.bg.blit(blob, (randint(0, self.screen_w), randint(0, self.screen_h)))
                # placeholder for self.sm.switch_scn(i)