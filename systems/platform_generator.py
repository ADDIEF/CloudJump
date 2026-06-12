from ursina import *
import random

class PlatformGenerator(Entity):
    def __init__(self, player, score_manager, audio_manager): 
        super().__init__()
        self.player = player
        self.score_manager = score_manager
        self.audio = audio_manager
        self.platforms = [] 
        self.pool = []      
        
        for _ in range(25):
            p = Entity(model='cube', texture='assets/textures/platform_tex', collider='box', color=color.white, unlit=True, enabled=False)
            self.pool.append(p)
        
        self.score_manager.reset()
        
        self.spawn_platform(pos=(0, -1, 0), scale=(12, 1, 12), is_start=True)
        
        for i in range(15):
            self.spawn_next_platform()
            self.platforms[-1].passed = True
            
            
    def spawn_platform(self, pos, scale, is_start=False):
        p = self.pool.pop(0)
        p.model = random.choice(['cube', 'sphere'])
        p.texture = 'assets/textures/platform_tex'
        p.position = pos
        p.scale = scale
        p.enabled = True
        p.passed = is_start
        self.platforms.append(p)

    def spawn_next_platform(self):
        last = self.platforms[-1]
        size_x, size_y, size_z = random.uniform(4, 7), 0.5, random.uniform(4, 6)
        new_x = last.x + random.uniform(-5, 5)
        new_z = last.z + random.uniform(4, 7)
        new_y = last.y + random.uniform(1.8, 2.2)
        self.spawn_platform(pos=(new_x, new_y, new_z), scale=(size_x, size_y, size_z))

    def update(self):
        # 1. Generación de nuevas plataformas
        if self.player.y > self.platforms[-1].position.y - 10:
            self.spawn_next_platform()
            
        # 2. Lógica de puntuación
        for p in self.platforms[:]:
            if not p.passed and self.player.y > p.position.y + 1:
               
                if self.player.velocity_y > -1.0: 
                    p.passed = True
                    self.score_manager.add_point()
                    self.audio.play_cristal()
            
            # 3. Limpieza de plataformas viejas
            if p.y < self.player.y - 15:
                self.platforms.remove(p)
                p.enabled = False
                self.pool.append(p)