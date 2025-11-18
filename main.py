import pygame
import sys

from settings import WIDTH, HEIGHT, TITLE, FPS
from engine.scene_manager import SceneManager

# Importamos directamente la escena del nivel 1
from scenes.park import ParkScene

def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    manager = SceneManager(screen)

    # Cargar directamente la escena del nivel 1
    try:
        first_scene = ParkScene(manager)
        print("✔ Nivel 1 (ParkScene) cargado correctamente.")
        manager.push(first_scene)
    except Exception as e:
        print("❌ ERROR al cargar ParkScene:", e)
        pygame.quit()
        sys.exit(1)

    while True:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            manager.handle_event(event)

        manager.update(dt)
        manager.draw()
        pygame.display.flip()

if __name__ == "__main__":
    main()
