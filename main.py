import pygame
from sys import exit as sys_exit
import assets.aesthetic_vals as aes

from scenes.scene_manager import SceneManager
from scenes.scn_intro import IntroScene

# initialization of objs
pygame.init()

def get_center(surf1: pygame.Surface, surf2: pygame.Surface) -> tuple[int,int]:
    """ dimensions in px result if surf2 were at centre of surf1 """
    return (surf1.width - surf2.width) // 2, (surf1.height - surf2.height) // 2

# pygame display
screen = pygame.display.set_mode((640, 580), pygame.RESIZABLE)
# TODO: think it went pygame.image.load() > pygame.display.set_icon()
pygame.display.set_caption(aes.TITLE)

# managing scns
sm = SceneManager(screen, IntroScene)
sm.curr_scene.bg_reset() # update once before loop

# basic
clock = pygame.time.Clock()

# specific
ask_user = "" # for tk

# main loop
while sm.running:
    clock.tick(30)

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            sm.running = False
        sm.curr_scene.on_event(event)

    # blit bg at centre of screen each frame
    screen.blit(sm.curr_scene.bg, get_center(screen, sm.curr_scene.bg))

    pygame.display.flip()

# quitting program
pygame.quit()
sys_exit()