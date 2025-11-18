import pygame
from settings import PALETTE

class Narrator:
    """Narrador externo con subtítulos y beep de voz (placeholder).
    Cola de líneas; cada línea se muestra durante visible_time segundos.
    """
    def __init__(self, font, visible_time=2.5):
        self.font = font
        self.queue = []
        self.active = None
        self.timer = 0.0
        self.visible_time = visible_time
        # carga segura del beep (opcional)
        try:
            self.beep = pygame.mixer.Sound("assets/audio/narrator_beep.wav")
        except Exception:
            self.beep = None

    def say(self, text):
        """Encola una línea para mostrar."""
        if text:
            self.queue.append(str(text))

    def clear(self):
        self.queue.clear()
        self.active = None
        self.timer = 0.0

    def update(self, dt):
        """Avanza el temporizador y pasa a la siguiente línea si toca."""
        if not self.active and self.queue:
            self.active = self.queue.pop(0)
            self.timer = 0.0
            if self.beep:
                try:
                    self.beep.play()
                except Exception:
                    pass
        if self.active:
            self.timer += dt
            if self.timer >= self.visible_time:
                self.active = None

    def draw(self, surf):
        """Dibuja la caja y el texto en la parte inferior de la pantalla."""
        if not self.active:
            return
        margin = 20
        text = self.active
        w, h = surf.get_size()
        # caja semi-transparente
        box_h = 88
        box = pygame.Surface((w, box_h), pygame.SRCALPHA)
        box.fill((20, 20, 25, 180))
        surf.blit(box, (0, h - box_h - 10))
        # render texto (wrap simple)
        lines = self._wrap_text(text, w - margin * 2)
        for i, line in enumerate(lines):
            rendered = self.font.render(line, True, PALETTE.get("white", (255,255,255)))
            surf.blit(rendered, (margin, h - box_h + 8 + i * (rendered.get_height() + 2)))

    def _wrap_text(self, text, max_width):
        """Divide el texto en líneas para que quepan en max_width."""
        words = text.split(" ")
        lines = []
        cur = ""
        for w in words:
            test = (cur + " " + w).strip()
            if self.font.size(test)[0] <= max_width:
                cur = test
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines
