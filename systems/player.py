from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import math

class Player(FirstPersonController):
    def __init__(self, audio_manager, position=(0, 2, 0), **kwargs): 
        super().__init__(position=position, model='cube', visible=False, **kwargs)
        self.audio = audio_manager
        self.gravity = 0.8
        self.jump_height = 3.5
        self.speed = 7
        self.altura_ojos = 4.5 
        self.camera_pivot.y = self.altura_ojos
        
        # Atributos de movimiento
        self.prev_y = self.y
        self.velocity_y = 0
        self.coyote_timer = 0
        self.coyote_time_max = 0.12
        
        # Estamina para correr
        self.stamina = 100
        self.can_run = True

    def jump(self):
        # Salto con Coyote Time
        if self.coyote_timer > 0:
            super().jump()
            self.audio.play_salto()
            self.coyote_timer = 0

    def update(self):
        # 1. Lógica de Correr y Estamina
        if held_keys['left shift'] and self.can_run and self.stamina > 0:
            self.speed = 12
            self.stamina = max(0, self.stamina - 20 * time.dt)
            if self.stamina <= 0: self.can_run = False
        else:
            self.speed = 7
            if self.stamina < 100:
                self.stamina = min(100, self.stamina + 10 * time.dt)
                if self.stamina >= 30: self.can_run = True

        # 2. Física base
        self.velocity_y = self.y - self.prev_y
        self.prev_y = self.y
        
        if self.grounded: self.coyote_timer = self.coyote_time_max
        else: self.coyote_timer -= time.dt
        
        if not self.grounded and self.velocity_y < 0: self.gravity = 1.2
        else: self.gravity = 0.8
        
        super().update()
        
        # Lógica de audio y animaciones
        if self.y < -10 and not self.grounded:
            if not self.audio.sfx_caida.playing:
                self.audio.play_caida()
        
        is_moving = self.grounded and (self.forward or self.left or self.right or self.back)
        if is_moving:
            self.camera_pivot.y = self.altura_ojos + (math.sin(time.time() * 12) * 0.03)
        else:
            self.camera_pivot.y = lerp(self.camera_pivot.y, self.altura_ojos, 0.2)
            
        if not self.grounded:
            self.camera_pivot.y = lerp(self.camera_pivot.y, self.altura_ojos, 0.05)