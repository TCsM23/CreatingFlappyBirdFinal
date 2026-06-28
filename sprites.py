from settings import *

class PipeUp(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        original_image = pygame.image.load(join('images', 'pipeUp.png')).convert_alpha()
        self.image = pygame.transform.scale(original_image, (500, 500))
        self.rect = self.image.get_frect(center = pos)

        self.direction = Vector2(-1, 0)
        self.speed = 300

        self.mask = pygame.mask.from_surface(self.image)

    def movement(self, dt):
        self.rect.center += self.direction * self.speed * dt

        if self.rect.right <= 0:
            self.kill()

    def update(self, dt):
        self.movement(dt)

class PipeDown(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        original_image = pygame.image.load(join('images', 'pipeDown.png')).convert_alpha()
        self.image = pygame.transform.scale(original_image, (500, 500))
        self.rect = self.image.get_frect(center = pos)

        self.direction = Vector2(-1, 0)
        self.speed = 300

        self.mask = pygame.mask.from_surface(self.image)

    def movement(self, dt):
        self.rect.center += self.direction * self.speed * dt

        if self.rect.right <= 0:
            self.kill()

    def update(self, dt):
        self.movement(dt)

class InvisibleTrigger(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.image = pygame.Surface((50, WINDOW_HEIGHT), pygame.SRCALPHA)

        self.image.fill((0,0,0,0))

        self.rect = self.image.get_rect(center = pos)

        self.direction = Vector2(-1, 0)
        self.speed = 300

    def movement(self, dt):
        self.rect.center += self.direction * self.speed * dt

        if self.rect.right <= 0:
            self.kill()

    def update(self, dt):
        self.movement(dt)