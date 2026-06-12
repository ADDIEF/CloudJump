from ursina import *
import math

class GameUI(Entity):
    def __init__(self, score_manager=None, player=None):
        super().__init__(parent=camera.ui)
        self.score_manager = score_manager
        self.player = player
        
        # Barra de Estamina (Solo la barra)
        self.stamina_bar_bg = Entity(parent=self, model='quad', color=color.black, scale=(0.2, 0.02), position=(0.7, 0.45))
        self.stamina_bar = Entity(parent=self, model='quad', color=color.cyan, scale=(0.19, 0.015), position=(0.7, 0.45))
        
        # Texto de Score
        self.texto_score = Text(text='Score: 0 | Record: 0', position=(-0.85, 0.45), scale=3, font='assets/fonts/IndieFlower.ttf')

    def update(self):
        if self.player:
            self.stamina_bar.scale_x = (self.player.stamina / 100) * 0.19
            
            tiempo_color = time.time() * 0.5
            self.stamina_bar.color = color.hsv( (tiempo_color * 100) % 360, 1, 1)

        self.texto_score.scale = 3 + (math.sin(time.time() * 2) * 0.15)
        self.texto_score.x = -0.85 + (math.cos(time.time() * 1.5) * 0.005)
        self.texto_score.y = 0.45 + (math.sin(time.time() * 1.5) * 0.005)

    def actualizar_score(self, nuevo_score, record):
        self.texto_score.text = f'Score: {nuevo_score} | Record: {record}'