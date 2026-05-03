import pygame
from sys import exit as sys_exit
from assets import aesthetic_vals as aes
from scenes.all_scenes import d_scenes, v
from utils.button_logic import b
from utils.text_blit import text_blit
from utils.modify_notes import *

# initialization of objs
pygame.init()

# modules
curr_scene = "intro" # in d_scenes.keys()
v.curr_note = label_note_w_date() # TODO: fix the confusion with adding .txt

# basic
screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)
# TODO: think it went pygame.image.load() > pygame.display.set_icon()
pygame.display.set_caption(aes.TITLE)

clock = pygame.time.Clock()

v.bg.fill((aes.colours["60%"]))

# specific
ask_user = "" # for tk

# main loop
running = True
while running:
    clock.tick(v.fps)

    events_lst = pygame.event.get()
    v.pressed_keys = pygame.key.get_pressed() # retrieve keys for non-events

    # updating screen
    screen.blit(v.bg, (v.bg_coords))
    b.btn_pos, b.btn_names_obs = d_scenes[curr_scene]()

    if curr_scene != "intro": # notify user of basic mechanic
        text_blit(v.bg, "press esc to move back", v.subtext_font, ("center", v.basic_margin), aes.colours["30%"])

    b.mouse_pos = pygame.mouse.get_pos()
    b.clicked = b.detect_clicks() # check for button collision
    if len(b.clicked) > 0: pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    elif (curr_scene == "note_write") and (v.field.get_rect(topleft=(v.add_tuples(v.coords_field, v.bg_coords))).collidepoint(b.mouse_pos)): 
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_IBEAM)
    else: pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    for event in events_lst:
        # basic events
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.VIDEORESIZE:
            v.screen_w, v.screen_h = event.size 
            v.bg_coords = (v.screen_w - v.bg.get_width())//2, (v.screen_h - v.bg.get_height())//2
            screen = pygame.display.set_mode((v.screen_w, v.screen_h), pygame.RESIZABLE)
            if curr_scene == "note_write": # update field
                v.coords_field = (v.BG_W - v.field.get_width()) //2, (v.BG_H - v.field.get_height()) //3

        # btns, btn_pos return statements used here
        if (curr_scene in ("intro", "note_write")) and (event.type == pygame.MOUSEBUTTONUP):
            for label in b.clicked:
                if curr_scene == "intro": 
                    curr_scene = label # move to whichever menu clicked on
                    b.clicked = [] # reset for the next scene

                elif label == "save": 
                    rewrite_file(f"{notes_root}{v.curr_note}.txt", v.typed_out)
                elif label == "open":
                    ask_user = open_and_file("read", v.curr_note)
                    if ask_user == v.curr_note: break # means errorneous return
                    v.curr_note = ask_user.removesuffix(".txt") # .txt always added externally
                    with open(f"{notes_root}{ask_user}", "r", encoding="utf-8") as f: v.typed_out = f.read().splitlines()
                    if not v.typed_out: v.typed_out = [""] # for if file is empty
                elif label == "del":
                    open_and_file("delete", v.curr_note)
                elif label == "rename": # save then rename
                    v.curr_note = ask_rename_file(v.curr_note, v.typed_out)

        if (curr_scene != "intro") and (event.type == pygame.KEYDOWN): 
            if event.key == pygame.K_ESCAPE: curr_scene = "intro"
            if curr_scene == "note_write": 
                # check if special char (esc, et cetera). note key if yes, note letter/symbol if no
                if not event.unicode.isprintable(): v.eventkeys = event.key; v.typing = [None, 0]
                else: v.typing = [event.unicode, 0]; v.eventkeys = None # reinitialize letter and reset counter
        
        elif curr_scene == "note_write":
            # type letter, pause, see if letter is being repeated, repeat letter
            # for v.typing: [letter, frame after same letter]
            if (v.typing[0] != None):
                # if first instance or after pause
                if (v.typing[1] == 0) or (v.typing[1] > v.REPEAT_KEY_PAUSE):
                    v.typed_out[-1] += v.typing[0]
                v.typing[1] += 1 # add one frame

            if event.type == pygame.KEYUP: # pygame.KEYDOWN check before
                v.typing = [None, 0] # second item unused here

    pygame.display.flip()

# quitting program
pygame.quit()
sys_exit()