import pygame
from settings import PALETTE

class Button:
    """Botón simple con manejo de eventos y aspecto básico o imagen opcional."""
    def __init__(self, rect, text, font, on_click, skin_path=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        self.on_click = on_click
        self.hover = False
        self.pressed = False
        self.skin = None
        if skin_path:
            try:
                img = pygame.image.load(skin_path).convert_alpha()
                self.skin = pygame.transform.smoothscale(img, (self.rect.w, self.rect.h))
            except Exception:
                self.skin = None

    def handle_event(self, event, audio=None):
        if event.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.pressed = True
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.pressed and self.rect.collidepoint(event.pos):
                # click confirmado
                if audio and hasattr(audio, "play_click"):
                    try:
                        audio.play_click()
                    except Exception:
                        pass
                if self.on_click:
                    self.on_click()
            self.pressed = False

    def draw(self, surf):
        if self.skin:
            surf.blit(self.skin, self.rect.topleft)
        else:
            color = PALETTE.get("accent2", (120,140,180)) if self.hover else PALETTE.get("accent", (90,110,140))
            pygame.draw.rect(surf, color, self.rect, border_radius=12)
            pygame.draw.rect(surf, PALETTE.get("shadow", (40,40,40)), self.rect, 2, border_radius=12)
        txt = self.font.render(self.text, True, PALETTE.get("white", (255,255,255)))
        txtr = txt.get_rect(center=self.rect.center)
        surf.blit(txt, txtr)
