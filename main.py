import pygame
from src.grid import Grid
from src.camera import Camera
from src.player import Player
# ============================
# CONFIGURACIÓN INICIAL
# ============================
HEIGHT, WIDTH, FPS = 800, 800, 60
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mars Habitat Builder")

GROUND  = pygame.image.load("img/terrain/ground.png").convert_alpha()
BLOCK  = pygame.image.load("img/terrain/block1x1.png").convert_alpha()
BLOCK2  = pygame.image.load("img/terrain/block2x2x2.png").convert_alpha()
BLOCK3  = pygame.image.load("img/terrain/block4x4x4.png").convert_alpha()
Assets = {"ground":{"img":GROUND, "dimension":(1,1,0), "name":"ground" }, 
            "block1":{"img":BLOCK, "dimension":(1,1,1),"name":"block" },
            "block2":{"img":BLOCK2, "dimension":(2,2,2),"name":"block2" },
            "block3":{"img":BLOCK3, "dimension":(4,4,4),"name":"block3" },
            }
asset_selection ={1:"block1", 2:"block2", 3:"block3"}
camera = Camera()
grid = Grid(camera)
player = Player(camera,grid, Assets)

running = True

grid.generate_ground(GROUND)

while running:
    
    events = pygame.event.get()
    grid.camera.handle_input(events)

    for event in events:
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Selección numérica
            player.set_action(event.key)
            if pygame.K_0 <= event.key <= pygame.K_9:
                numero = event.key - pygame.K_0
                if numero in asset_selection:
                    player.set_selected_asset(asset_selection[numero])

        player.execute_action(event)



    grid.update_blocks_position()

    screen.fill((20, 20, 20))
    grid.sprite_layers.draw(screen)
    

    pygame.display.flip()
    clock.tick(FPS)
