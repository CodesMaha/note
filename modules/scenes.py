import pygame
from .text_blit import text_blit, note_blit
from . import aesthetic_vals as aes # for colours

# TODO: these functions will probably be modularised into separate files?

def intro_draw(v) -> tuple[dict[str, tuple[int,int]], dict[str, pygame.surface.Surface]]:
    ''' draw three buttons for the three menus, and a heading with the .exe title. '''

    v.bg.fill((aes.colours["60%"])) # reset bg b4 adding content

    # add title to title screen
    text_blit(v.bg, aes.TITLE, v.heading_font, ("center", (v.BG_H/5)), aes.colours["10%"])

    buttons: dict[str, pygame.Surface] = {"note_write": None, "note_read": None, "settings": None}
    BTN_LABELS = list(buttons.keys())

    btn_positions: dict[str, tuple[int, int]] = {
        BTN_LABELS[0]: (v.btn_margin+ (v.BG_W/4 - v.BUTTON_WIDTH)/2, (2* v.BG_H/4) - (v.BUTTON_HEIGHT/2)),
        BTN_LABELS[1]: (v.btn_margin+ v.BG_W/2 + (v.BG_W/4 - v.BUTTON_WIDTH)/2, (2* v.BG_H/4) - (v.BUTTON_HEIGHT/2)),
        BTN_LABELS[2]: ((v.BG_W - v.BUTTON_WIDTH)/2, (2.5* v.BG_H/4))
    }

    for label, j in zip(BTN_LABELS, ["write note", "read note", "open menu"]):
        # define and colour in buttons
        buttons[label] = pygame.surface.Surface((v.BUTTON_WIDTH, v.BUTTON_HEIGHT))
        buttons[label].fill(aes.colours["30%"])
        text_blit(buttons[label], j, v.body_font, ("center","center"), aes.colours["text"])
        v.bg.blit(buttons[label], btn_positions[label]) # add options btns then btn text
    
    # just for later calculation; get positions as according to screen
    for label, j in btn_positions.items():
        btn_positions[label] = (j[0] +v.bg_coords[0]), (j[1] +v.bg_coords[1])
    
    return btn_positions, buttons

def note_write_draw(v) -> None:
    '''
    include writing field. max char per line: 16. newlines will be added automatically.
    three buttons: discard note, save note, open note
    '''
    # TODO: add three buttons. also use tkinter for "open note" button 

    # initialize surfaces
    v.bg.fill((aes.colours["60%"])) # main col for field
    field = pygame.surface.Surface((v.BG_W //1.5, v.BG_H //2.5))
    field.fill((aes.colours["30%"]))

        # handle typing
    max_char = (field.get_width() // (v.body_font.size('W')[0])) -1 # max chars per line
    max_lines = field.get_height() // (v.body_font.size('W')[1])

    if (v.pressed_keys[pygame.K_BACKSPACE]):
        if (v.typed_out[-1]) and ((v.typing[1] == 0) or (v.typing[1] > v.REPEAT_KEY_PAUSE)):
            v.typed_out[-1] = v.typed_out[-1][:-1] # one less if backspace is pressed
        v.typing[1] += 1 # add frame
        # remove blank line and reset timer if not first line
        if (not v.typed_out[-1]) and (len(v.typed_out) > 1): v.typed_out.pop(); v.typing[1] = 0


    if (len(v.typed_out) < max_lines) and (v.eventkeys == pygame.K_RETURN):
        v.typed_out.append("") # one more line if enter is pressed

    # remove added characters after limit reached
    if (len(v.typed_out) == max_lines) and (len(v.typed_out[-1]) >= max_char//2):
        v.typed_out[-1] = v.typed_out[-1][:max_char//2]
    # edge/bug case where whole lines are removed?
    if len(v.typed_out) > max_lines: v.typed_out = v.typed_out[:max_lines]
    
    # format for line wrapping
    if len(v.typed_out[-1]) >= max_char:
        last_word_sep: str = v.typed_out[-1].rsplit(" ", 1)

        if len(last_word_sep) < 2: # if word takes up full line
            last_word_sep.append(last_word_sep[0][-1]) # take last char to next line
            v.typed_out[-1] = v.typed_out[-1][:-1] # remove last char from previous line
        else:
            v.typed_out[-1] = last_word_sep[0]

        v.typed_out.append(last_word_sep[1])

    # blit the lines onto field
    note_blit(field, v.typed_out, v.body_font, [16,12], aes.colours["text"])

        # handle a save button

    v.bg.blit(field, ((v.BG_W - field.get_width()) //2, (v.BG_H - field.get_height()) //3))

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