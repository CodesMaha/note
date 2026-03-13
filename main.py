import pygame
from sys import exit as sys_exit
# from modules.text_blit import text_blit
from modules import aesthetic_vals as aes # data
from modules.scenes import curr_scene, scenes
# from tkinter import messagebox
# user_input = messagebox.askokcancel(message="continuing will quit execution")

# initialization
pygame.init()
curr_scene = "intro"

class Values:
    '''universal values held together in one class.
    initialized with default placeholders that can be modified'''
    def __init__(self):
            # basic
        self.fps: int = 24

        self.BG_W, self.BG_H = 640, 580 # fixed obj for content
        self.bg_coords = 0,0 # .topleft
        self.bg = pygame.surface.Surface((self.BG_W, self.BG_H))
        # actual display that can be resized
        self.screen_w, self.screen_h = self.BG_W, self.BG_H

            # objs
        # event detection
        self.typing: list[None | str, int] = [None, 0]

        # button parametres
        self.BUTTON_HEIGHT = self.BG_H/10
        self.BUTTON_WIDTH = (self.BG_W/2) - (self.BG_W/8)
        self.btn_margin = (self.BG_W/8) # gap between button and boundary

        # font
        self.body_font = pygame.font.SysFont('monospace', 32)
        self.heading_font = pygame.font.SysFont('monospace', 92, True)

        # write in note_write_draw.field
        self.REPEAT_KEY_PAUSE = self.fps/4
        self.typed_out = [""] # strings separated by lines
        self.pressed_keys = pygame.key.get_pressed()
        self.eventkeys: int | None = None # from event.key over event.unicode
v = Values() # initialize instance

# objects
# basic
screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)
# TODO: think it went pygame.image.load() > pygame.display.set_icon()
pygame.display.set_caption(aes.TITLE)

clock = pygame.time.Clock()

v.bg.fill((aes.colours["60%"]))

# specific (not in use)
# subvars unneeded in preceeding class

def draw(screen: pygame.surface.Surface, v, _colours) -> None:
    '''all drawing of objects in this function.
    will be run repeatedly during execution by loop'''

    # no need to fill screen since no content is blitted onto it

    # the bg is where all content will lie
    screen.blit(v.bg, (v.bg_coords))
    return scenes[curr_scene](v) # call the current draw func for curr_scene

# main loop
running = True
while running:
    clock.tick(v.fps)

    v.pressed_keys = pygame.key.get_pressed()

    # updating screen
    if curr_scene in ("note_write", "settings", "note_read"):
        draw(screen, v, aes.colours) # no need to return
    elif curr_scene in ("", "intro"): # TODO: buttons for the other menus
        btn_positions_, buttons_ = draw(screen, v, aes.colours)

    events_lst = pygame.event.get()
    for event in events_lst:
        # basic events
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.VIDEORESIZE:
            v.screen_w, v.screen_h = event.size 
            v.bg_coords = (v.screen_w - v.bg.get_width())//2, (v.screen_h - v.bg.get_height())//2
            screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)
        # TODO: make resizing work?

        if curr_scene == "intro": # btns, btn_pos return statements used here
            if event.type == pygame.MOUSEBUTTONUP:
                mouse_pos = pygame.mouse.get_pos() # check if mouse collide w any btn
                for label, button, i in zip(buttons_.keys(), buttons_.values(), btn_positions_.values()):
                    if button.get_rect(topleft=i).collidepoint(mouse_pos):
                        curr_scene = label
        elif v.pressed_keys[pygame.K_ESCAPE]: curr_scene = "intro"
        
        elif curr_scene == "note_write":

            # type letter, pause, see if letter is being repeated, repeat letter
            # for v.typing: [letter, frame after same letter]
            if (v.typing[0] != None):
                # if first instance or after pause
                if (v.typing[1] == 0) or (v.typing[1] > v.REPEAT_KEY_PAUSE):
                    v.typed_out[-1] += v.typing[0]
                v.typing[1] += 1 # add one frame

            if event.type == pygame.KEYDOWN:
                # check if special char (esc, et cetera). note key if yes, note letter/symbol if no
                if not event.unicode.isprintable(): v.eventkeys = event.key; v.typing = [None, 0]
                else: v.typing = [event.unicode, 0]; v.eventkeys = None # reinitialize letter and reset counter
            if event.type == pygame.KEYUP:
                v.typing = [None, 0] # second item unused here

    pygame.display.flip()

# quitting program
pygame.quit()
sys_exit()