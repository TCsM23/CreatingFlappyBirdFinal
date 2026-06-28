from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        original_img = pygame.image.load(join('images', 'bird.png')).convert_alpha().convert_alpha()
        self.image = pygame.transform.scale(original_img, (130,130))
        self.rect = self.image.get_frect(center = pos)
        
        self.velocity = Vector2(0, 0)

        self.gravityIntensity = 800
        self.jumpStrength = -400

    def get_input(self):
        keys = pygame.key.get_just_pressed()
        if keys[pygame.K_SPACE]:
            self.jump()

    def jump(self):
        self.velocity.y = self.jumpStrength
    
    def gravity(self, dt):
        self.velocity.y += self.gravityIntensity * dt

        self.rect.centery += self.velocity.y * dt

    def update(self, dt):
        self.get_input()
        self.gravity(dt)