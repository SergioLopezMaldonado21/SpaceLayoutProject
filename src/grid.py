
import pygame
from src.block import Block
from src.camera import Camera
from typing import Dict, Tuple

class Grid():

    class _Grid_layout(dict[Tuple[int,int,int],str]):
        def __setitem__(self, key, value):
            if not (isinstance(key, tuple) and len(key) == 3 and all(isinstance(i, int) for i in key)):
                raise TypeError(f"Clave inválida {key}")
            if not isinstance(value, str):
                raise TypeError(f"Valor inválido {value}")
            super().__setitem__(key, value)

    def __init__(self,camera):
        self.map = Grid._Grid_layout()
        self.camera = camera 
        self.sprite_layers = pygame.sprite.LayeredUpdates()

    def generate_ground(self, ground):
        for i in range(5, 30):
            for j in range(-5, 20):
                # z=0 visual, pero capa MUY baja para no tapar nada
                sprite = Block((i, j, 0), ground)
                layer  = i + j + -10
                self.map[(i,j,0)]= "ground"
                self.sprite_layers.add(sprite, layer=layer)
    def add_asset(self, asset, asset_space, layer, pos, preview_block=None):
        img = asset["img"]
        name = asset["name"]
        dimension = asset["dimension"]

        sprite = Block(pos, img)

        # ✅ si viene del preview, copiamos el rect exacto
        if preview_block is not None:
            sprite.rect.midbottom = preview_block.rect.midbottom
           


        # Registrar colisiones lógicas
        for cell in asset_space:
            self.map[cell] = name

        # Agregar sprite
        self.sprite_layers.add(sprite, layer=layer)


    def update_blocks_position(self):
        """Actualiza todos los sprites con la cámara."""
        self.sprite_layers.update(self.camera)
        

    

