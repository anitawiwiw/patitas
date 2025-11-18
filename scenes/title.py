import pygame
from settings import WIDTH, HEIGHT, TITLE, PALETTE
from engine.ui import Button 
from scenes.park import ParkScene
class TitleScene:
    def __init__(self, manager):
        self.manager = manager
        self.font = pygame.font.SysFont("Arial", 56)
        self.small_font = pygame.font.SysFont("Arial", 32)
        self.button = Button(
            rect=(WIDTH//2 - 120, HEIGHT//2 + 60, 240, 70),
            text="Comenzar",
            font=self.small_font,
            on_click=self.start_game
        )

    def start_game(self):
        from scenes.park import ParkScene
        self.manager.replace(ParkScene(self.manager))


    def handle_event(self, event):
        self.button.handle_event(event)

    def update(self, dt):
        pass

    def draw(self):
        screen = self.manager.screen
        screen.fill((30, 40, 55))
        title = self.font.render(TITLE, True, PALETTE["white"])
        tr = title.get_rect(center=(WIDTH//2, HEIGHT//2 - 70))
        screen.blit(title, tr)
        self.button.draw(screen)
