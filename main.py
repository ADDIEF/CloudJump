from ursina import *
from systems.player import Player
from systems.platform_generator import PlatformGenerator
from systems.score import ScoreManager
from systems.clouds import CloudManager
from systems.audio_manager import AudioManager
from systems.ui import GameUI

app = Ursina()

window.title = "CloudJump"
window.bloom = True 

audio_manager = AudioManager()
score_manager = ScoreManager(audio_manager=audio_manager)

player = Player(audio_manager=audio_manager, position=(0, 5, 0))

game_ui = GameUI(score_manager=score_manager, player=player)
score_manager.game_ui = game_ui

generador = PlatformGenerator(player=player, score_manager=score_manager, audio_manager=audio_manager)
nubes = CloudManager(player=player, platform_generator=generador)

game_ui.actualizar_score(score_manager.score, score_manager.high_score)

black_fade = Entity(
    parent=camera.ui, 
    model='quad', 
    color=color.black, 
    scale=(2, 2), 
    alpha=0, 
    z=-10
)

cielo = Entity(
    model='sphere',
    texture='assets/skyboxes/sky_gradient',
    scale=10000,
    double_sided=True,
    unlit=True,
    ignore_fog=True,
    render_queue=0
)

# --- LÓGICA DE REINICIO ---
is_resetting = False

def do_reset():
    global is_resetting
    player.position = (0, 5, 0)
    player.velocity_y = 0 
    
    score_manager.reset() 
    
    # Reciclamos plataformas
    for p in generador.platforms:
        p.enabled = False
        generador.pool.append(p)
    generador.platforms.clear()
    
    generador.spawn_platform(pos=(0, 0, 0), scale=(12, 1, 12), is_start=True)
    for i in range(15):
        generador.spawn_next_platform()
        
    black_fade.animate('alpha', 0, duration=1.0)
    is_resetting = False

def reiniciar_juego():
    global is_resetting
    if is_resetting: return
    is_resetting = True
    
    audio_manager.stop_all_sfx() 
    audio_manager.sfx_caida.stop() 
    
    black_fade.animate('alpha', 1, duration=0.5)
    invoke(do_reset, delay=0.8)

# --- INPUT Y UPDATE ---
def input(key):
    if key == 'escape': application.quit()
    if key == 'r': reiniciar_juego()

def update():
    nubes.update()
    cielo.y = player.y
    game_ui.update()
    
    if not is_resetting and len(generador.platforms) > 0:
        if player.y < generador.platforms[0].y - 35:
            reiniciar_juego()

app.run()