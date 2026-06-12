from ursina import *
import random

class CloudManager(Entity):
    def __init__(self, player, platform_generator):
        super().__init__()
        self.player = player
        self.generador = platform_generator
        self.clouds = []
        # Generar nubes iniciales
        for i in range(30):
            self.crear_nube()

    def crear_nube(self):
        # Usamos la plataforma 5 (índice 4) como referencia central
        idx = min(4, len(self.generador.platforms) - 1)
        ref = self.generador.platforms[idx].position

        x = ref.x + random.uniform(-70, 70)
        y = ref.y + random.uniform(10, 50)
        z = ref.z + random.uniform(20, 80)
        
        c = Entity(
            model='quad',
            texture='assets/textures/cloud.png',
            billboard=True,
            scale=(random.uniform(10, 25), random.uniform(8, 12)),
            color=color.rgba(255, 255, 255, 200),
            position=(x, y, z),
            unlit=True
        )
        c.velocidad = random.uniform(0.5, 1.5)
        self.clouds.append(c)

    def update(self):
        for c in self.clouds:
            c.z -= time.dt * c.velocidad
            
            # Reciclaje: si la nube se pasa o queda muy abajo del jugador
            if c.z < -20 or c.y < self.player.y - 10:
                # Obtenemos referencia de la plataforma 5 (índice 4)
                idx = min(4, len(self.generador.platforms) - 1)
                ref = self.generador.platforms[idx].position
                
                c.x = ref.x + random.uniform(-70, 70)
                c.y = ref.y + random.uniform(10, 50)
                # Aparecen siempre con un rango de profundidad amplio (20 a 80)
                c.z = ref.z + random.uniform(20, 80)