import pygame
import os

class Character:
    """Personaje controlable con stats y movimiento por destino (move_to)."""
    def __init__(self, name, x, y, sprite_path=None, size=(64,64)):
        self.name = name
        self.pos = pygame.Vector2(x, y)
        self.target = pygame.Vector2(x, y)
        self.speed = 140  # px/seg
        self.radius = max(size)//2
        self.sprite = None
        self.size = size
        self.stats = {
            "bondad": 0,
            "curiosidad": 0,
            "energia": 10,
            "confianza": 0
        }
        if sprite_path:
            try:
                img = pygame.image.load(os.path.join("assets","images", sprite_path)).convert_alpha()
                self.sprite = pygame.transform.smoothscale(img, size)
            except Exception:
                self.sprite = None

    def move_to(self, x, y):
        self.target.update(x, y)

    def update(self, dt):
        delta = self.target - self.pos
        d = delta.length()
        if d > 1:
            step = min(self.speed * dt, d)
            self.pos += delta.normalize() * step

    def draw(self, surf):
        if self.sprite:
            r = self.sprite.get_rect(center=(int(self.pos.x), int(self.pos.y)))
            surf.blit(self.sprite, r)
        else:
            pygame.draw.circle(surf, (145, 180, 170), (int(self.pos.x), int(self.pos.y)), self.radius)
            pygame.draw.circle(surf, (55, 65, 81), (int(self.pos.x), int(self.pos.y)), self.radius, 2)

    # --- ESTADÍSTICAS ---
    def add_stat(self, key, value=1):
        self.stats[key] = self.stats.get(key, 0) + value

    def set_stat(self, key, value):
        self.stats[key] = value

    def get_stat(self, key):
        return self.stats.get(key, 0)


class NPC:
    """NPC simple que tiene rect para interacción y sprite opcional."""
    def __init__(self, x, y, sprite_path=None, w=48, h=64, name="npc"):
        self.rect = pygame.Rect(0,0,w,h)
        self.rect.center = (x,y)
        self.name = name
        self.sprite = None
        try:
            if sprite_path:
                img = pygame.image.load("assets/images/" + sprite_path).convert_alpha()
                self.sprite = pygame.transform.smoothscale(img, (w, h))
        except Exception:
            self.sprite = None

    def draw(self, surf):
        if self.sprite:
            r = self.sprite.get_rect(center=self.rect.center)
            surf.blit(self.sprite, r)
        else:
            pygame.draw.rect(surf, (180,160,190), self.rect, border_radius=8)
            pygame.draw.rect(surf, (55,65,81), self.rect, 2, border_radius=8)
