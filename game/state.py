class GameState:
    """Estado global del juego: estadísticas globales, flags, y estadísticas por personaje."""
    def __init__(self):
        # estadisticas globales del jugador (afectan narrativa)
        self.stats = {
            "bondad": 0,
            "curiosidad": 0,
            "valor": 0
        }
        # banderas de eventos importantes
        self.flags = {
            "vio_mariposa": False,
            "reunio_con_clara": False,
            "fue_rescatado": False
        }
        # estadisticas individuales por personaje (ejemplo: Tobi, Bruno, Luna)
        # estructura: { "Tobi": {"bondad": 0, "energia":10, ...}, ... }
        self.characters = {}

    # --- métodos globales ---
    def add(self, key, value=1):
        self.stats[key] = self.stats.get(key, 0) + value

    def set_flag(self, key, value=True):
        self.flags[key] = value

    def get_flag(self, key):
        return self.flags.get(key, False)

    # --- manejo de personajes ---
    def ensure_character(self, name):
        if name not in self.characters:
            self.characters[name] = {
                "bondad": 0,
                "curiosidad": 0,
                "energia": 10,
                "confianza": 0
            }

    def set_char_stat(self, name, key, value):
        self.ensure_character(name)
        self.characters[name][key] = value

    def add_char_stat(self, name, key, value=1):
        self.ensure_character(name)
        self.characters[name][key] = self.characters[name].get(key, 0) + value

    def get_char_stat(self, name, key):
        self.ensure_character(name)
        return self.characters[name].get(key, 0)
