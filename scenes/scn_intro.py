""" intro has a title and buttons leading to other scenes """

import pygame
import assets.aesthetic_vals as aes
from .scene_manager import Scene

class IntroScene(Scene):
    """ initial scn """
    def __init__(self):
        self.BG_W, self.BG_H = self.bg.size
        # initial screen has same dimensions as constant bg
        self.screen_w, self.screen_h = self.BG_W, self.BG_H    
    
    def bg_reset(self):
        """ fill bg with primary col """
        self.bg.fill(aes.colours["60%"]) # erase any content already blit
    
    def on_event(self, gvn_event):

        if gvn_event.type == pygame.VIDEORESIZE:
            self.screen.fill((0,0,0)) # erase literally all content
            self.screen_w, self.screen_h = gvn_event.size
            self.bg_reset()