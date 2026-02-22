import pyray as pr
from entity import Entity

class Player(Entity):
    JUMP_FORCE = 20
    GRAVITY = 0.5
    def __init__(self, texture:pr.Texture2D):
        super().__init__(texture)
        self.position = pr.Vector2(100, 300)
        self.is_jumping = False
    
    def update_player(self, action):
        self.velocity.x = 0
        self.velocity.y = 0
        self.velocity.y += self.GRAVITY
        if self.position.y >= 300:
            self.velocity.y = 0
            self.position.y = 300
            self.is_jumping = False
        if action.name == "JUMP" and not self.is_jumping:
            self.velocity.y = -self.JUMP_FORCE
            self.is_jumping = True
          
        super().update()

    