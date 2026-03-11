import pygame
from .text_blit import text_blit, note_blit
from . import aesthetic_vals as aes # for colours

# TODO: these functions will probably be modularised into separate files?

def intro_draw(v) -> tuple[dict[str, tuple[int,int]], dict[str, pygame.surface.Surface]]:
    ''' draw three buttons for the three menus, and a heading with the .exe title. '''

    v.bg.fill((aes.colours["60%"])) # reset bg b4 adding content

    # add title to title screen
    text_blit(v.bg, aes.title, v.heading_font, ("center", (v.bg_h/5)), aes.colours["10%"])

    buttons: dict = {"note_write": None, "note_read": None, "settings": None}
    btn_labels = list(buttons.keys())

    btn_positions = {
        btn_labels[0]: (v.btn_margin+ (v.bg_w/4 - v.button_width)/2, (2* v.bg_h/4) - (v.button_height/2)),
        btn_labels[1]: (v.btn_margin+ v.bg_w/2 + (v.bg_w/4 - v.button_width)/2, (2* v.bg_h/4) - (v.button_height/2)),
        btn_labels[2]: ((v.bg_w - v.button_width)/2, (2.5* v.bg_h/4))
    }

    for label, j in zip(btn_labels, ["write note", "read note", "open menu"]):
        # define and colour in buttons
        buttons[label] = pygame.surface.Surface((v.button_width, v.button_height))
        buttons[label].fill(aes.colours["30%"])
        text_blit(buttons[label], j, v.body_font, ("center","center"), aes.colours["text"])
        v.bg.blit(buttons[label], btn_positions[label]) # add options btns then btn text
    
    return btn_positions, buttons

def note_write_draw(v) -> None:
    '''
    include writing field. max char per line: 16. newlines will be added automatically.
    three buttons: discard note, save note, open note
    '''
    # TODO: add three buttons. also use tkinter for "open note" button 

    # initialize surfaces
    v.bg.fill((aes.colours["60%"])) # main col for field
    field = pygame.surface.Surface((v.bg_w //2, v.bg_h /3))
    field.fill((aes.colours["30%"]))

        # handle typing
    max_char = field.get_width() // (v.body_font.size('W')[0]) # max chars per line
    max_lines = field.get_height() // (v.body_font.size('W')[1])

    if (len(v.typed_out) < max_lines) and (v.eventkeys == pygame.K_RETURN):
        v.typed_out.append("") # one more line if enter is pressed

    if (len(v.typed_out) == max_lines and len(v.typed_out[-1]) >= max_char//2):
        v.typed_out[-1] = v.typed_out[-1][:max_char//2] # remove added characters
    # edge/bug case where whole lines are removed?
    if len(v.typed_out) > max_lines: v.typed_out = v.typed_out[:max_lines]

    if (len(v.typed_out[-1]) > 0) and ((v.pressed_keys[pygame.K_BACKSPACE]) or (v.pressed_keys[pygame.K_DELETE])):
        if (v.typing[1] == 0) or (v.typing[1] > v.repeat_key_pause):
            v.typed_out[-1] = v.typed_out[-1][:-1] # one less if backspace or delete key is pressed
        v.typing[1] += 1 # add frame
    
    # format for line wrapping
    if len(v.typed_out[-1]) >= max_char:
        last_word_sep: str = v.typed_out[-1].rsplit(" ", 1)

        if len(last_word_sep) < 2: # if word takes up full line
            last_word_sep.append(last_word_sep[0][-1]) # take last char to next line
            v.typed_out[:-1]
        else:
            v.typed_out[-1] = last_word_sep[0]

        v.typed_out.append(last_word_sep[1])

    # blit the lines onto field
    note_blit(field, v.typed_out, v.body_font, (0,0), aes.colours["text"])

        # handle a save button

    v.bg.blit(field, (v.screen_w //4, v.screen_h /4))

# TODO: work on the other menus
def note_read_draw(v) -> None:
    v.bg.fill((aes.colours["60%"])) # reset
    text_blit(v.bg, "nothing here", v.body_font, ("center", "center"), aes.colours["text"])
def settings_draw(v) -> None:
    v.bg.fill((aes.colours["60%"])) # reset
    text_blit(v.bg, "nothing here 2", v.body_font, ("center", "center"), aes.colours["text"])

curr_scene = "" # in scenes.keys()
scenes: dict[str,] = { # when accessed: scenes[curr_scene]
    "intro": intro_draw, # intro is always at start
    "note_write": note_write_draw,
    "note_read": note_read_draw,
    "settings": settings_draw
}