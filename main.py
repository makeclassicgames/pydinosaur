import pyray as pr
from enum import Enum
from player import Player
from timer import Timer 
from obstacle import Obstacle

class State(Enum):
    INIT = 1
    TITLE = 2
    GAME = 3
    END = 4

class Action(Enum):
    NONE = 0
    START = 1
    JUMP = 2
    DOWN = 3

state = State.INIT
action = Action.NONE
player = None
obstacles = []
timer = None

def create_obstacle():
    obstacles.append(Obstacle())

def init():
    global player,timer
    pr.init_window(800, 600, "Hola, Mundo!")
    pr.set_target_fps(60)
    player = Player(pr.load_texture("assets/idle0.png"))
    timer = Timer(180, create_obstacle, repeat=True)


def read_input():
    global action
    if pr.is_key_pressed(pr.KEY_ENTER):
        action = Action.START
    elif pr.is_key_pressed(pr.KEY_SPACE):
        action = Action.JUMP
    elif pr.is_key_pressed(pr.KEY_DOWN):
        action = Action.DOWN
    else:
        action = Action.NONE
   

def update():
    global state, action
    match state:
        case State.INIT:
            state = State.TITLE
        case State.TITLE:
            if action == Action.START:
                state = State.GAME
        case State.GAME:
            player.update_player(action)
            
            timer.update()
            for obstacle in obstacles:
                obstacle.update()
            # Colisiones
            for obstacle in obstacles:
                if pr.check_collision_recs(player.collider, obstacle.collider):
                    state = State.END  
        case State.END:
            if action == Action.START:
                state = State.INIT
                obstacles.clear()

def draw():
    global state
    pr.begin_drawing()
    pr.clear_background(pr.RAYWHITE)
    match state:
        case State.INIT:
            pr.draw_text(f"Inicio", 190, 200, 20, pr.BLACK)
        case State.TITLE:
            pr.draw_text(f"Titulo; presiona ENTER para jugar", 190, 200, 20, pr.BLACK)
        case State.GAME:
            player.draw()
            for obstacle in obstacles:
                obstacle.draw()
        case State.END:
            pr.draw_text(f"Fin del juego. Presiona ENTER para reiniciar", 190, 200, 20, pr.BLACK)
    pr.end_drawing()

#Init
init()

# Bucle principal
while not pr.window_should_close():
    # Input
    read_input()
    # Update (por hacer)
    update()
    # Draw
    draw()
#Finalización
pr.close_window()