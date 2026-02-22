import pyray as pr
from entity import Entity
from random import randint

class Obstacle(Entity):
    def __init__(self):
        self.type = randint(0, 2) #(0: catus1, 1: catus2, 2: cactus3)
        texture = pr.load_texture(f"assets/cactus{self.type}.png")
        super().__init__(texture)
        self.position = pr.Vector2(800, 300)
        self.velocity = pr.Vector2(-2, 0)
        self.scale = 3.5
     
    
