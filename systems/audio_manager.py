from ursina import *

class AudioManager:
    def __init__(self):
        self.vol_sfx = 0.3
        self.ambiente = Audio('assets/sounds/ambiente.ogg', loop=True, autoplay=True, volume=0.2)
        self.sfx_pasos = Audio('assets/sounds/pasos.wav', autoplay=False, loop=True, volume=0.1)
        self.sfx_salto = Audio('assets/sounds/salto.wav', autoplay=False, volume=0.3)
        self.sfx_caida = Audio('assets/sounds/caida.wav', autoplay=False, volume=0.5)
        self.sfx_cristal = Audio('assets/sounds/cristal.wav', autoplay=False, volume=0.15)
        self.sfx_logro = Audio('assets/sounds/logro.wav', autoplay=False, volume=0.4)

    def set_sfx_volume(self, volume):
        self.vol_sfx = volume
        for sfx in [self.sfx_pasos, self.sfx_salto, self.sfx_caida, self.sfx_cristal, self.sfx_logro]:
            sfx.volume = volume

    def stop_all_sfx(self):
        for sfx in [self.sfx_pasos, self.sfx_salto, self.sfx_caida, self.sfx_cristal, self.sfx_logro]:
            sfx.stop()

    def play_caida(self): self.sfx_caida.play()
    def play_cristal(self): self.sfx_cristal.play()
    def play_logro(self): self.sfx_logro.play()
    def play_salto(self): self.sfx_salto.play()