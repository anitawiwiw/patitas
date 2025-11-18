# scenes/park.py (versión solicitada con D + B + A)
import pygame
import json
import random
from settings import WIDTH, HEIGHT, ASSETS_IMAGES
from engine.narrator import Narrator
from game.actor import Character, NPC
from game.state import GameState
from game.save_manager import has_item, set_inventory_item, set_flag

class ParkScene:
    def __init__(self, manager):
        self.manager = manager
        self.screen = manager.screen
        self.font = pygame.font.SysFont("Arial", 26)
        from game.save_manager import has_item
        
        # Inventario — carga desde partida guardada
        self.inv = {
            "palo": has_item("palo"),
            "llave": has_item("llave"),
            "hueso": has_item("hueso"),
            "pañuelo": has_item("pañuelo")
             }
        self.state = GameState()
        self.narrator = Narrator(self.font)

        with open("narrative/script_level1.json", encoding="utf-8") as f:
            self.script = json.load(f)

        # ---------------- INTRO EN PANTALLA BLANCA ----------------
        for line in self.script.get("intro", []):
            self.narrator.say(line)
        self.intro_finished = False

        # ---------------- FONDO PARQUE ----------------
        bg = pygame.image.load(ASSETS_IMAGES + "Parque abandonado.png").convert()
        self.bg = pygame.transform.smoothscale(bg, (WIDTH, HEIGHT))

        # ---------------- PERSONAJE PRINCIPAL (TRISTE) ----------------
        self.tobi = Character("Tobi", 240, 520, "tobi-caminando-triste.png", size=(175,175))

        # ---------------- BRUNO ----------------
        self.bruno = NPC(1100, 520, "bruno-frente.png", w=180, h=200, name="Bruno")
        try:
            img_side = pygame.image.load(ASSETS_IMAGES + "bruno-costado.png").convert_alpha()
            self.bruno_side = pygame.transform.smoothscale(img_side, (180,200))
        except:
            self.bruno_side = None

        self.bruno_visible = True
        self.spoke_bruno = False

        # ---------------- OBJETOS ----------------
        def load_scaled(name, w, h):
            return pygame.transform.smoothscale(
                pygame.image.load(ASSETS_IMAGES + name).convert_alpha(), (w,h)
            )

        self.obj_palo_rect = pygame.Rect(300, 540, 60, 60)
        self.img_palo = load_scaled("palo.png", 85,85)
        self.palo_revealed = False
        self.palo_taken = False

        self.obj_llave_rect = pygame.Rect(650, 580, 60,60)
        self.img_llave = load_scaled("llave.png", 100,100)
        self.llave_revealed = False
        self.llave_taken = False

        self.obj_caja_rect = pygame.Rect(900, 560, 90, 90)
        self.img_caja = load_scaled("cajon.png", 150,150)
        self.caja_visible = False
        self.caja_opened = False

        self.obj_trapo_true_rect = pygame.Rect(1150,500,70,70)
        self.obj_trapo_false_rect = pygame.Rect(750,520,70,70)
        self.img_trapo = load_scaled("trapo.png", 110,110)
        self.trapo_true_revealed = False
        self.trapo_false_revealed = False
        self.trapo_taken = False

        # ---------------- INVENTARIO ----------------
        self.inv = {"palo": False, "llave": False, "hueso": False}

        # ---------------- HINT CONTROL ----------------
        self.used_hint = {"palo": False, "llave": False, "caja": False}

        # ---------------- SISTEMA DE PARTÍCULAS OLFATO ----------------
        self.particles = []

    # ---------------- HERRAMIENTAS ----------------
    def dist(self, p, rect):
        return pygame.Vector2(p).distance_to(rect.center)

    def add_sniff_particles(self, pos):
        for _ in range(4):
            self.particles.append([
                [pos[0]+random.randint(-8,8), pos[1]+random.randint(-8,8)],
                [random.uniform(-0.5,0.5), random.uniform(-1.2,-0.2)],
                random.randint(5,10)
            ])

    # ---------------- EVENTOS ----------------
    def handle_event(self, event):
        if not self.intro_finished:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.narrator.active:
                    self.narrator.active = None
                return
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx,my = event.pos

            # Bruno interacción
            if self.bruno_visible and self.bruno.rect.collidepoint(mx,my):
                if not self.spoke_bruno:
                    self.spoke_bruno = True
                    for l in self.script["bruno_first"]:
                        self.narrator.say(l)
                else:
                    if not self.inv["hueso"]:
                        for l in self.script["bruno_needs"]:
                            self.narrator.say(l)
                    else:
                        for l in self.script["bruno_found"]:
                            self.narrator.say(l)
                        self.trapo_true_revealed = True
                        self.trapo_false_revealed = True
                        self.bruno_visible = False
                return

            # Movimiento con sprite triste siempre
            self.tobi.move_to(mx,my)

    # ---------------- UPDATE ----------------


    def update(self, dt):
       self.narrator.update(dt)

    # Espera a que termine la intro en pantalla blanca
       if not self.intro_finished:
        if not self.narrator.active and not self.narrator.queue:
            self.intro_finished = True
        return

       self.tobi.update(dt)
       p = pygame.Vector2(self.tobi.pos.x, self.tobi.pos.y)

    # =====================
    # PALO
    # =====================
       if not self.palo_taken and self.dist(p, self.obj_palo_rect) <= 50 and not self.used_hint["palo"]:
           for l in self.script["hint_palo"]: self.narrator.say(l)
           self.used_hint["palo"] = True
           self.add_sniff_particles(self.obj_palo_rect.center)

       if self.dist(p, self.obj_palo_rect) <= 20 and not self.palo_taken:
        set_inventory_item("palo", True)
        self.inv["palo"] = True
        self.palo_taken = True
        for l in self.script["palo"]: self.narrator.say(l)
        self.llave_revealed = True

    # =====================
    # LLAVE
    # =====================
       if self.llave_revealed and not self.llave_taken:
        if self.dist(p, self.obj_llave_rect) <= 50 and not self.used_hint["llave"]:
            for l in self.script["hint_llave"]: self.narrator.say(l)
            self.used_hint["llave"] = True
            self.add_sniff_particles(self.obj_llave_rect.center)

        if self.dist(p, self.obj_llave_rect) <= 20 and not self.llave_taken:
            set_inventory_item("llave", True)
            self.inv["llave"] = True
            self.llave_taken = True
            self.caja_visible = True
            for l in self.script["llave"]: self.narrator.say(l)

    # =====================
    # CAJA → HUESO
    # =====================
       if self.caja_visible and not self.caja_opened and self.inv["llave"]:
        if self.dist(p, self.obj_caja_rect) <= 50 and not self.used_hint["caja"]:
            for l in self.script["hint_caja"]: self.narrator.say(l)
            self.used_hint["caja"] = True
            self.add_sniff_particles(self.obj_caja_rect.center)

        if self.dist(p, self.obj_caja_rect) <= 20 and not self.caja_opened:
            set_inventory_item("hueso", True)
            self.inv["hueso"] = True
            self.caja_opened = True
            for l in self.script["caja"]: self.narrator.say(l)

    # =====================
    # BRUNO INTERACTIVO
    # =====================
       if self.inv["hueso"] and self.bruno_visible and self.dist(p, self.bruno.rect) <= 60:
        self.bruno_visible = False
        self.trapo_true_revealed = True
        self.trapo_false_revealed = True
        for l in self.script["bruno_found"]: self.narrator.say(l)

    # =====================
    # TRAPO VERDADERO
    # =====================
       if self.trapo_true_revealed and not self.trapo_taken:
        if self.dist(p, self.obj_trapo_true_rect) <= 20:
            set_inventory_item("pañuelo", True)
            self.inv["pañuelo"] = True
            self.trapo_taken = True
            for l in self.script["trapo"]: self.narrator.say(l)

    # =====================
    # TRAPO FALSO
    # =====================
       if self.trapo_false_revealed and not self.trapo_taken:
        if self.dist(p, self.obj_trapo_false_rect) <= 20 and not self.used_hint["trapo_false"]:
            for l in self.script["hint_trapo_false"]: self.narrator.say(l)
            self.used_hint["trapo_false"] = True

    # =====================
    # FIN DE NIVEL
    # =====================
       if self.inv["hueso"] and self.tobi.pos.x > WIDTH - 80:
        for l in self.script["end_level"]: self.narrator.say(l)
        self.state.set_flag("level1_done", True)

        # Partículas update
        for p in self.particles:
            p[0][0] += p[1][0]
            p[0][1] += p[1][1]
            p[2] -= 0.3
        self.particles = [p for p in self.particles if p[2] > 0]

    # ---------------- DRAW ----------------
    def draw(self):
        if not self.intro_finished:
            self.screen.fill((255,255,255))
            self.narrator.draw(self.screen)
            return

        # BLUR si huele objeto
        surf = self.bg
        if any([self.used_hint["palo"], self.used_hint["llave"], self.used_hint["caja"]]):
            blur = pygame.transform.smoothscale(self.bg, (WIDTH//6, HEIGHT//6))
            surf = pygame.transform.smoothscale(blur, (WIDTH,HEIGHT))
        self.screen.blit(surf, (0,0))

        # Objetos visibles
        if not self.palo_taken:
            self.screen.blit(self.img_palo, self.obj_palo_rect.topleft)
        if self.llave_revealed and not self.llave_taken:
            self.screen.blit(self.img_llave, self.obj_llave_rect.topleft)
        if self.caja_visible and not self.caja_opened:
            self.screen.blit(self.img_caja, self.obj_caja_rect.topleft)
        if self.trapo_true_revealed and not self.trapo_taken:
            self.screen.blit(self.img_trapo, self.obj_trapo_true_rect.topleft)

        # Partículas
        for p in self.particles:
            pygame.draw.circle(self.screen, (255,255,255), p[0], int(p[2]))

        # Bruno lado si cerca
        if self.bruno_visible:
            if self.bruno_side and self.dist(self.tobi.pos, self.bruno.rect) < 100:
                self.screen.blit(self.bruno_side, self.bruno.rect.topleft)
            else:
                self.bruno.draw(self.screen)

        self.tobi.draw(self.screen)
        self.narrator.draw(self.screen)
