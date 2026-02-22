import pyray as pr

class Entity:
    SPEED=200
    def __init__(self, texture:pr.Texture2D):
        self.texture = texture
        self.position = pr.Vector2(0, 0)
        self.velocity = pr.Vector2(0, 0)
        self.scale = 1.0
        self.collider = pr.Rectangle(self.position.x, 
                     self.position.y, 
                     self.texture.width * self.scale, 
                     self.texture.height * self.scale)

    def update(self):
        
        dt = pr.get_frame_time()
        self.position.x += self.SPEED * self.velocity.x * dt
        self.position.y += self.SPEED * self.velocity.y * dt
        self.collider.x = self.position.x
        self.collider.y = self.position.y
        self.collider.width = self.texture.width * self.scale
        self.collider.height = self.texture.height * self.scale

    def draw(self):
        pr.draw_texture_ex(self.texture, self.position, 0.0, self.scale, pr.WHITE)