import pygame
import math

class Camera:
    def __init__(self):
        self.offset = pygame.Vector2(0, 0)
        self.speed = 16
        self.dragging = False
        self._drag_start = None

        # --- Geometría base ---
        self._isoWidth = 64       # ancho del rombo visible (en px)
        self._isoHeight = 32      # alto del rombo visible (en px)
        self.z_scale = 1.0

        # --- Origen base del mapa (ajústalo según tu vista) ---
        self._baseOrigin = (400, 200)
        self._eps = 1e-6

    # -------------------------------------------
    # 🎮 Movimiento de cámara
    # -------------------------------------------
    def handle_input(self, events):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  self.offset.x += self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: self.offset.x -= self.speed
        if keys[pygame.K_w] or keys[pygame.K_UP]:    self.offset.y += self.speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  self.offset.y -= self.speed

        for e in events:
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 2:
                self.dragging = True
                self._drag_start = pygame.Vector2(e.pos)
            elif e.type == pygame.MOUSEBUTTONUP and e.button == 2:
                self.dragging = False
            elif e.type == pygame.MOUSEMOTION and self.dragging:
                delta = pygame.Vector2(e.pos) - self._drag_start
                self.offset += delta
                self._drag_start = pygame.Vector2(e.pos)

    # -------------------------------------------
    # 🔺 GRID → ISOMÉTRICO
    # -------------------------------------------
    def grid_to_iso(self, pos):
        """Transforma (i,j,k) → (x,y) en pantalla, sin compensar altura visual."""
        i, j, k = pos
        ox, oy = self._baseOrigin

        x = ox + self.offset.x + (i - j) * (self._isoWidth / 2)
        y = oy + self.offset.y + (i + j) * (self._isoHeight / 2)
        y -= k * self._isoHeight  # solo altura lógica (no visual)
        return (x, y, k)

    # -------------------------------------------
    # 🔺 ISOMÉTRICO → GRID
    # -------------------------------------------
    def iso_to_grid(self, pos):
        """
        Transforma coordenadas de pantalla (x,y,z) → (i,j,k) discretas.
        Redondea al bloque más cercano.
        """
        x, y, z = pos
        ox, oy = self._baseOrigin

        X = x - ox - self.offset.x
        Y = y - oy - self.offset.y

        u = X / (self._isoWidth / 2)
        v = Y / (self._isoHeight / 2)

        i = round((u + v) / 2)
        j = round((v - u) / 2)
        k = round(z / self.z_scale)
        return (i, j, k)
