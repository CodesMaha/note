""" constants that decide looks e.g. colour or dimensions"""

# TODO: decide colours for light and dark mode after scenes.settings_draw
# TODO: make buttons change colour when hovered over? to colours["interact"]

colours: dict[str, tuple[int,int,int]] = {
    "60%": (10, 23, 26), # primary
    "30%": (49, 103, 89), # secondary 
    "10%": (216, 197, 125), # accent
    "interact": (0,0,0), # secondary but darker or lighter
    "text": (227, 218, 160), # darkest or lightest value 
    "red": (171, 27, 15) # for del button
}

TITLE: str = "note"