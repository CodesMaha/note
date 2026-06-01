""" similar to an fsm where there is a sort of template for the scenes described here """

import pygame

class Scene:
    """ general outline of logic for updating a screen """
    scn_name: str = ""
    sm = None # another class
    screen: pygame.surface.Surface = None # actual display
    bg = pygame.Surface((640, 580)) # all content lies here
    
    def __init_subclass__(cls):
        cls.scn_name = cls.__name__ # save class name for keys

    def on_event(self, gvn_event: pygame.event.Event) -> None:
        """ ran in the main loop for every event in event.get """

    def on_restart(self) -> None:
        """ initial preparation upon scene start or restart """

class SceneManager:
    """ managing the different scenes. has a var running and cur_scene access """
    def __init__(self, screen, start_scn: Scene):
        # modify class attrs or all inst attr
        Scene.sm = self
        self.screen: pygame.Surface = screen
        Scene.screen = self.screen

        self.curr_scene: Scene = start_scn() # initialize as first scn
        self._scenes: dict[str, Scene] = {start_scn.__name__: self.curr_scene}

        self.running: bool = True

    def add_scn(self, given_scn: type[Scene]) -> None:
        """ new scene to known scenes while initializing """
        self._scenes[given_scn.scn_name] = given_scn()

    def switch_scn(self, given_scn_name: str) -> None:
        """ switch current scene (without storing previous scene) """
        self.curr_scene = self._scenes[given_scn_name]
        self.curr_scene.on_restart()