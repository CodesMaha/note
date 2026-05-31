""" 
some function for coordinate manipulation.
circular imports avoided since these are pretty basic funcs 
"""

import pygame # mostly type hinting

def get_mid1(w_h1:int, w_h2:int) -> int:
    """ get middle of either width or height """
    return (w_h1 - w_h2) // 2

def get_center(surf1: pygame.Surface, surf2: pygame.Surface) -> tuple[int,int]:
    """ dimensions in px result if surf2 were at centre of surf1 """
    return (surf1.width - surf2.width) // 2, (surf1.height - surf2.height) // 2

def add_tuples(*args) -> tuple[int]:
    ''' tuple comprehension for combining tuples '''
    return tuple(sum(vals) for vals in zip(*args))