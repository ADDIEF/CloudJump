from ursina import *
import os

class ScoreManager:
    def __init__(self, audio_manager):
        self.audio = audio_manager
        self.score = 0
        self.high_score = self.load_highscore()
        self.record_sonado = False
        # Aquí guardaremos la referencia a la UI
        self.game_ui = None  

    def load_highscore(self):
        if os.path.exists('highscore.txt'):
            with open('highscore.txt', 'r') as f:
                try: return int(f.read())
                except: return 0
        return 0

    def save_highscore(self):
        with open('highscore.txt', 'w') as f: f.write(str(self.high_score))

    def add_point(self):
        self.score += 1
        if self.score > self.high_score:
            if not self.record_sonado:
                self.audio.play_logro()
                self.record_sonado = True
            self.high_score = self.score
            self.save_highscore()
        
        # AVISAMOS A LA UI
        if self.game_ui:
            self.game_ui.actualizar_score(self.score, self.high_score)

    def reset(self):
        self.score = 0
        self.record_sonado = False
        # Esto limpia visualmente la UI al momento exacto de empezar
        if hasattr(self, 'game_ui') and self.game_ui:
            self.game_ui.actualizar_score(0, self.high_score)