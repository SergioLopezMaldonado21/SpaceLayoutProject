import pygame

class Block(pygame.sprite.Sprite):
    def __init__(self, pos, img=None):
        super().__init__()
        self.pos = tuple(map(int, pos))
        self._image = img.convert_alpha() if img else pygame.Surface((64, 64), pygame.SRCALPHA)
        self.rect = self._image.get_rect(midbottom=(0, 0))
        self._layer = sum(self.pos)

    @property
    def image(self):
        return self._image

    @image.setter
    def image(self, new_img):
        """Actualiza la imagen y su rect conservando el anclaje midbottom."""
        midbottom = self.rect.midbottom
        self._image = new_img.convert_alpha()
        self.rect = self._image.get_rect(midbottom=midbottom)

    def update(self, camera):
        x, y, _ = camera.grid_to_iso(self.pos)
        self.rect.midbottom = (round(x), round(y))


class PreviewBlock(Block):
    """Bloque semitransparente o ghost block."""
    def update(self, camera):
        x, y, _ = camera.grid_to_iso(self.pos)
        self.rect.midbottom = (round(x), round(y))
