""" universal values used in any module, except when unneeded to avoid circular imports. 
class methods define the scenes of the program or basically different draw functions. 
kind of like an fsm. """

import pygame
from .text_blit import text_blit
from . import aesthetic_vals as aes # for colours

pygame.init() # initialize for class

# TODO: these functions will probably be modularised into separate files? or merged with/class methods of Values?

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
        self.BUTTON_H = self.BG_H//10
        self.BUTTON_W = (self.BG_W//2) - (self.BG_W//8)
        self.btn_margin = self.BG_W//8 # gap between button and boundary

        self.basic_margin = self.btn_margin//5 # 16, for any other margin

        # font
        self.subtext_font = pygame.font.SysFont('monospace', 16)
        self.body_font = pygame.font.SysFont('monospace', 32)
        self.heading_font = pygame.font.SysFont('monospace', 92, True)

        # write in note_write_update.self.field
        self.field = pygame.surface.Surface((self.BG_W //1.5, self.BG_H //2.5))
        self.coords_field: tuple[int, int] = (self.BG_W - self.field.get_width()) //2, (self.BG_H - self.field.get_height()) //3
        self.REPEAT_KEY_PAUSE = self.fps//4
        self.typed_out = [""] # strings separated by lines
        self.pressed_keys = pygame.key.get_pressed()
        self.eventkeys: int | None = None # from event.key over event.unicode
        self.curr_note: str = "" # .txt externally appended

    def add_tuples(self, fir_tuple, sec_tuple) -> tuple[int, ...]:
        ''' tuple comprehension for combining two tuples for coords. args must be same len() '''
        return tuple(i+j for i, j in zip(fir_tuple, sec_tuple))

    def intro_update(self) -> tuple[dict[str, tuple[int,int]], dict[str, pygame.surface.Surface]]:
        ''' draw three buttons for the three menus, and a heading with the .exe title '''

        self.bg.fill((aes.colours["60%"])) # reset bg b4 adding content
        text_blit( # add credit js to intro section
            self.bg, "@ CodesMaha / MahaCodes", self.subtext_font, 
            ["center", (self.BG_H - self.subtext_font.get_height()) - (self.basic_margin//2)], 
            aes.colours["30%"] # secondary has no account for readability, unlike text
        )

        # add title to title screen
        text_blit(self.bg, aes.TITLE, self.heading_font, ("center", (self.BG_H//5)), aes.colours["10%"])

        # the keys here are passed to curr_scene. the j val later is used for the gui
        buttons: dict[str, pygame.Surface] = {"note_write": None, "note_read": None, "settings": None}
        btn_labels = list(buttons.keys())

        btn_positions: dict[str, tuple[int, int]] = {
            btn_labels[0]: (self.btn_margin+ (self.BG_W//4 - self.BUTTON_W)//2, (2* self.BG_H//4) - (self.BUTTON_H//2)),
            btn_labels[1]: (self.btn_margin+ self.BG_W//2 + (self.BG_W//4 - self.BUTTON_W)//2, (2* self.BG_H//4) - (self.BUTTON_H//2)),
            btn_labels[2]: ((self.BG_W - self.BUTTON_W)//2, (2.5* self.BG_H//4))
        }

        for label, j in zip(btn_labels, ["write note", "read note", "settings"]):
            # define and colour in buttons
            buttons[label] = pygame.surface.Surface((self.BUTTON_W, self.BUTTON_H))
            buttons[label].fill(aes.colours["30%"])
            text_blit(buttons[label], j, self.body_font, ("center","center"), aes.colours["text"])
            self.bg.blit(buttons[label], btn_positions[label]) # add options btns then btn text
        
        # just for later calculation; get positions as according to screen
        for label, j in btn_positions.items():
            btn_positions[label] = (j[0] +self.bg_coords[0]), (j[1] +self.bg_coords[1])
        
        return btn_positions, buttons

    def note_write_update(self) -> tuple[dict[str, tuple[int,int]], dict[str, pygame.surface.Surface]]:
        '''
        include writing self.field. max char per line: 16. newlines will be added automatically.
        three buttons: delete note, save note, open note
        '''
        # TODO: add three buttons. also use tkinter for "open note" button 

        # initialize surfaces
        self.bg.fill((aes.colours["60%"])) # main col for self.field
        self.field = pygame.surface.Surface((self.BG_W //1.5, self.BG_H //2.5))
        self.field.fill((aes.colours["30%"]))

            # handle typing
        max_char = (self.field.get_width() // (self.body_font.size('W')[0])) -1 # max chars per line
        max_lines = self.field.get_height() // (self.body_font.size('W')[1])

        if (self.pressed_keys[pygame.K_BACKSPACE]):
            if (self.typed_out[-1]) and ((self.typing[1] == 0) or (self.typing[1] > self.REPEAT_KEY_PAUSE)):
                self.typed_out[-1] = self.typed_out[-1][:-1] # one less if backspace is pressed
            self.typing[1] += 1 # add frame
            # remove blank line and reset timer if not first line
            if (not self.typed_out[-1]) and (len(self.typed_out) > 1): self.typed_out.pop(); self.typing[1] = 0

        if (len(self.typed_out) < max_lines) and (self.eventkeys == pygame.K_RETURN):
            self.typed_out.append("") # one more line if enter is pressed

        # remove added characters after limit reached
        if (len(self.typed_out) == max_lines) and (len(self.typed_out[-1]) >= max_char//2):
            self.typed_out[-1] = self.typed_out[-1][:max_char//2]
        # edge/bug case where whole lines are removed?
        if len(self.typed_out) > max_lines: self.typed_out = self.typed_out[:max_lines]
        
        # format for line wrapping
        if len(self.typed_out[-1]) >= max_char:
            last_word_sep: str = self.typed_out[-1].rsplit(" ", 1)

            if len(last_word_sep) < 2: # if word takes up full line
                last_word_sep.append(last_word_sep[0][-1]) # take last char to next line
                self.typed_out[-1] = self.typed_out[-1][:-1] # remove last char from previous line
            else:
                self.typed_out[-1] = last_word_sep[0]

            self.typed_out.append(last_word_sep[1])

        # blit the lines onto self.field
        text_blit(self.field, self.typed_out, self.body_font, [self.basic_margin,self.basic_margin//2], aes.colours["text"])
        self.bg.blit(self.field, self.coords_field)

            # handle a save button
        buttons: dict[str, pygame.Surface] = {"save": None, "del": None, "open": None}
        btn_labels = list(buttons.keys())

        btn_positions: dict[str, tuple[int, int]] = { # left to right
            btn_labels[0]: ((self.BG_W - self.field.get_width())//2, (2.5* self.BG_H//4)),
            btn_labels[1]: ((self.BG_W//2) - (self.BUTTON_W//4), (2.5* self.BG_H//4)),
            btn_labels[2]: (self.field.get_width() - (self.BUTTON_W//2) + (self.BG_W - self.field.get_width())//2, (2.5* self.BG_H//4))
        }

        for label in btn_labels: # no need to zip since gui and in-code labels are identical
            buttons[label] = pygame.surface.Surface((self.BUTTON_W//2, self.BUTTON_H))
            if label == "del": # del btn is for deleting a note
                buttons[label].fill(aes.colours["red"])
            else: buttons[label].fill(aes.colours["30%"])
            text_blit(buttons[label], label, self.body_font, ("center","center"), aes.colours["text"])
            self.bg.blit(buttons[label], btn_positions[label]) # add options btns then btn text
        
        # set calcs as according to screen, not js bg
        for label, val in btn_positions.items():
            btn_positions[label] = (val[0] +self.bg_coords[0]), (val[1] +self.bg_coords[1])
        else: # TODO: modify_notes.ask_rename_file + transparency
            label = "rename"
            buttons[label] = pygame.surface.Surface((self.field.get_width(), self.BUTTON_H//2))
            buttons[label].fill(aes.colours["60%"]) # TODO: transparency?
            text_blit(buttons[label], self.curr_note, self.subtext_font, [0, "center"], aes.colours["text"])
            btn_positions[label] = self.coords_field[0], self.coords_field[1] - buttons[label].get_height()
            self.bg.blit(buttons[label], btn_positions[label])
        
        return btn_positions, buttons

    # TODO: work on the other menus
    def note_read_update(self) -> None:
        self.bg.fill((aes.colours["60%"])) # reset
        text_blit(self.bg, "nothing here", self.body_font, ("center", "center"), aes.colours["text"])
    def settings_update(self) -> None:
        self.bg.fill((aes.colours["60%"])) # reset
        text_blit(self.bg, "nothing here 2", self.body_font, ("center", "center"), aes.colours["text"])
v = Values()

scenes: dict[str,] = { # when accessed: scenes[v.curr_scene]
    "intro": v.intro_update, # intro is always at start
    "note_write": v.note_write_update,
    "note_read": v.note_read_update,
    "settings": v.settings_update
}