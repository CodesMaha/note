import pygame

def text_blit(
        chosen_surface: pygame.surface.Surface, 
        chosen_string: str, 
        font: pygame.font.Font, 
        coords: tuple[int|str, int|str], 
        colour: tuple[int, int, int]) -> None:
    '''easier way to blit text onto surface. 
    adding "center" will put coord at surface center'''

    text_img = font.render(chosen_string, True, colour)

    if coords[0] in ("centre", "center"):
        coords = (chosen_surface.get_width()-text_img.get_width())/2, coords[1]
    if coords[1] in ("centre", "center"):
        coords = coords[0], (chosen_surface.get_height()-text_img.get_height())/2

    chosen_surface.blit(text_img, (coords[0], coords[1]))

def note_blit(
        chosen_surface: pygame.surface.Surface, 
        chosen_strings: list[str], 
        font: pygame.font.Font, 
        coords: list[int|str, int|str], 
        colour: tuple[int, int, int]) -> None:
    '''easier way to blit text onto surface. 
    list of strings separated into lines, pre-formatting needed.
    also add a vertical bar at the end for the typing effect'''

    height_counter: int = coords[1]
    font_char_h = font.size("W")[1]
    for i, line in enumerate(chosen_strings):
        if i >= len(chosen_strings)-1: # adding vertical bar
            text_img = font.render(line+"|", True, colour)
        else: text_img = font.render(line, True, colour)

        if height_counter == 0: # if starting
            chosen_surface.blit(text_img, (coords))
            continue
        
        coords[1] = height_counter
        height_counter += font_char_h

        chosen_surface.blit(text_img, (coords))