import pygame
from sys import exit as sys_exit
from modules.scenes import scenes, v # pygame.init()
from modules.text_blit import text_blit
from modules import aesthetic_vals as aes # data
from modules.modify_notes import *
# from tkinter import messagebox || not in use
# user_input = messagebox.askokcancel(message="continuing will quit execution")

# initialization of objs
# modules
curr_scene = "intro" # in scenes.keys()
curr_note = label_note_w_date()

# basic
screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)
# TODO: think it went pygame.image.load() > pygame.display.set_icon()
pygame.display.set_caption(aes.TITLE)

clock = pygame.time.Clock()

v.bg.fill((aes.colours["60%"]))

# specific (not in use)

# main loop
running = True
while running:
    clock.tick(v.fps)

    v.pressed_keys = pygame.key.get_pressed() # retrieve keys for non-events

    # updating screen
    screen.blit(v.bg, (v.bg_coords))
    if curr_scene in ("intro", "note_write"): # TODO: buttons for the other menus
        btn_positions_, buttons_ = scenes[curr_scene]()
    else:
        scenes[curr_scene]()

    if curr_scene != "intro": # notify user of basic mechanic
        text_blit(v.bg, "press esc to move back", v.subtext_font, ("center", v.basic_margin), aes.colours["30%"])

    events_lst = pygame.event.get()
    for event in events_lst:
        # basic events
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.VIDEORESIZE:
            v.screen_w, v.screen_h = event.size 
            v.bg_coords = (v.screen_w - v.bg.get_width())//2, (v.screen_h - v.bg.get_height())//2
            screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)

        # btns, btn_pos return statements used here
        if (curr_scene in ("intro", "note_write")) and (event.type == pygame.MOUSEBUTTONUP):
            mouse_pos = pygame.mouse.get_pos() # check if mouse collide w any btn
            for label, button, i in zip(buttons_.keys(), buttons_.values(), btn_positions_.values()):
                if not (button.get_rect(topleft=i).collidepoint(mouse_pos)): continue

                if curr_scene == "intro": curr_scene = label # move to whichever menu clicked on

                if curr_scene == "note_write":
                    if label == "save": 
                        rewrite_file(f"total_notes/{curr_note}.txt", v.typed_out)
                    if label == "open": # TODO: implement this check in a non-cursed way
                        v.typed_out = open_and_file("read"), v.typed_out
                        if not v.typed_out[0]: v.typed_out = v.typed_out[1]
                        else: v.typed_out = v.typed_out[0]
                    if label == "del":
                        open_and_file("delete")

        elif (curr_scene != "intro") and (v.pressed_keys[pygame.K_ESCAPE]): curr_scene = "intro"
        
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