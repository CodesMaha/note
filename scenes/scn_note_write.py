""" placeholder scene """

import pygame
from .scene_manager import Scene
import assets.aesthetic_vals as aes
from assets.aes_objs import body_font
from utils.coord_calc import get_center

class WriteNoteScene(Scene):
    """ scn for pulling a note"""
    def __init__(self):
        self.screen_w, self.screen_h = self.bg.size
    
    def bg_reset(self):
        self.bg.fill(aes.colours["60%"])

        # placeholder text
        text_img = body_font.render("nothing to see here 0", True, aes.colours["text"])
        self.bg.blit(text_img, get_center(self.bg, text_img))
    
    def on_restart(self):
        self.bg_reset()
    
    def on_event(self, gvn_event):
        
        if gvn_event.type == pygame.VIDEORESIZE:
            self.on_restart()
        
        if (gvn_event.type == pygame.KEYDOWN) and (gvn_event.key == pygame.K_ESCAPE):
            self.sm.switch_scn("IntroScene")