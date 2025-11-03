import pygame
from src.block import Block, PreviewBlock
class Player():
    def __init__(self, camera, grid, assets):
        self.camera = camera
        self.grid_position = [0,0,0]
        self.grid = grid
        
        self._action = None
        self._selected_asset = None
        self._assets = assets
     

        self.prev_block = PreviewBlock(self.grid_position)
        self.grid.sprite_layers.add(self.prev_block, layer=0)
    def set_action(self, key_pressed):
        actions = {113: "add_block", 101: "remove_block"}
        if key_pressed in actions:
            if self._action   !=  actions[key_pressed]:
                print("La acción es:", actions[key_pressed])
            self._action  = actions[key_pressed]

    def set_selected_asset(self, asset):
        if asset in  self._assets :
            if self._selected_asset  !=  self._assets[asset]:
                print("Selected_Asset", self._assets[asset])
            self._selected_asset = self._assets[asset]

    def execute_action(self, event):
        self.update_position()
        if self._action == "add_block":
            asset_space, layer, center = self.preview_add_asset()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if len(asset_space) > 0:
                    self.grid.add_asset(
                        self._selected_asset,
                        asset_space,
                        layer,
                        center,
                        preview_block=self.prev_block  # 👈 aquí está la clave
                    )
                    print("Se agregó bloque en:", center)



    def update_position(self):
        x, y = pygame.mouse.get_pos()
        mouse_position = [x, y, 0]

        mouse_grid_position = list(self.camera.iso_to_grid(mouse_position))

        max_height = 100
        while self.grid.map.get(tuple(mouse_grid_position))  and mouse_position[2] < max_height:
            
            mouse_position[2] += 1
            mouse_grid_position = list(self.camera.iso_to_grid(mouse_position))
        self.grid_position = mouse_grid_position

    def preview_add_asset(self):
        img = self._selected_asset["img"]
        dimension = self._selected_asset["dimension"]  # (dx, dy, dz)
        name = self._selected_asset["name"]
        pos = self.grid_position
        asset_space = []
        state = False
        layer = 0

        dx, dy, dz = dimension

        # --- 1. Calcular volumen ocupado ---
        for i in range(pos[0] -dx  + 1, pos[0] + 1):
            for j in range(pos[1] -dy  + 1, pos[1]  + 1):
                for k in range(pos[2], pos[2] + dz):
                    asset_space.append((i, j, k))

        # --- 2. Calcular anclaje visual (esquina frontal-inferior) ---



        # --- 3. Verificar si el espacio está libre ---
        if not any(k in self.grid.map for k in asset_space):
            state = True
            anchor_pos = (pos[0], pos[1], pos[2])
            layer = pos[0] + pos[1] +  pos[2] 
            self.prev_block.pos = anchor_pos
            self.prev_block.image = img  # 👈 setter limpia el rect automáticamente
            self.prev_block.update(self.camera)
            self.grid.sprite_layers.change_layer(self.prev_block, layer)

            #print(f"Anclaje: {anchor_pos} | midbottom: {self.prev_block.rect.midbottom}")

        if state:
            return asset_space, layer, anchor_pos
        return [], None, None
