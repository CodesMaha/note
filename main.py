import pygame
from sys import exit as sys_exit
import assets.aesthetic_vals as aes
import utils.coord_calc as cc

from scenes.scene_manager import SceneManager
from scenes.scn_intro import IntroScene
from scenes.scn_note_write import WriteNoteScene
from scenes.scn_note_read import ReadNoteScene
from scenes.scn_settings import SettingsScene

# initialization of objs
pygame.init()

# pygame display
screen = pygame.display.set_mode((640, 580), pygame.RESIZABLE)
# TODO: think it went pygame.image.load() > pygame.display.set_icon()
pygame.display.set_caption(aes.TITLE)

# managing scns
sm = SceneManager(screen, IntroScene)
sm.curr_scene.on_restart() # update once before loop
sm.add_scn(WriteNoteScene)
sm.add_scn(ReadNoteScene)
sm.add_scn(SettingsScene)

# basic
clock = pygame.time.Clock()

# specific
# ask_user = "" // for tk

# main loop
while sm.running:
    clock.tick(30)

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            sm.running = False
        sm.curr_scene.on_event(event)

    # blit bg at centre of screen each frame
    screen.blit(sm.curr_scene.bg, cc.get_center(screen, sm.curr_scene.bg))

    pygame.display.flip()

# quitting program
pygame.quit()
sys_exit()