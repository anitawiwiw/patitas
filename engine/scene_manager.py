import pygame
import pygame

class SceneManager:
    """Gestor simple de escenas en pila.
    Cada escena debe exponer: handle_event(event), update(dt), draw()
    """
    def __init__(self, screen):
        self.screen = screen
        self._stack = []

    # pila de escenas
    def push(self, scene):
        """Agrega escena encima. scene recibe manager en su constructor opcional."""
        self._stack.append(scene)
        # si la escena tiene método on_enter, llámalo
        if hasattr(scene, "on_enter"):
            try:
                scene.on_enter()
            except Exception:
                pass

    def pop(self):
        if not self._stack:
            return
        top = self._stack.pop()
        if hasattr(top, "on_exit"):
            try:
                top.on_exit()
            except Exception:
                pass
        return top

    def replace(self, scene):
        """Reemplaza la escena superior por otra."""
        self.pop()
        self.push(scene)

    def current(self):
        return self._stack[-1] if self._stack else None

    def handle_event(self, event):
        cur = self.current()
        if not cur:
            return
        # primero la escena
        try:
            cur.handle_event(event)
        except Exception:
            pass
        # opcionalmente botones o UI global podrían manejarse aquí

    def update(self, dt):
        cur = self.current()
        if not cur:
            return
        try:
            cur.update(dt)
        except Exception as e:
            # evitar que un fallo rompa todo
            print("Error update scene:", e)

    def draw(self):
        cur = self.current()
        if not cur:
            # limpiar pantalla
            self.screen.fill((0,0,0))
            return
        try:
            cur.draw()
        except Exception as e:
            print("Error draw scene:", e)
