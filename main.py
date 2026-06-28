from settings import *
from player import Player
from sprites import *
from groups import AllSprites

from random import randint, choice 

class Game:
    def __init__(self):
        # setup
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Flappy Bird')
        self.clock = pygame.time.Clock()
        self.running = True
        self.bg_surface = pygame.image.load(join('images', 'background.png')).convert_alpha()
        self.bg_stretch = pygame.transform.scale(self.bg_surface, (WINDOW_WIDTH, WINDOW_HEIGHT))

        # sprites
        self.all_sprites = AllSprites()
        self.player_sprites = pygame.sprite.Group()
        self.pipe_sprites = pygame.sprite.Group()
        self.trigger_sprites = pygame.sprite.Group()

        # pipe custom timer
        self.spawn_pipe_event = pygame.USEREVENT + 1
        pygame.time.set_timer(self.spawn_pipe_event, 1200)

        self.score_value = 0
        self.score_font = pygame.font.Font(None, 50)

        # player sprite
        self.player = Player(
            pos = ((WINDOW_WIDTH/2) - 100, WINDOW_HEIGHT/2),
            groups = (self.all_sprites, self.player_sprites)
        )


    def floor_ceiling_collision(self):
        if self.player.rect.top <= 0 or self.player.rect.bottom > WINDOW_HEIGHT - 30:
            pygame.quit()
            sys.exit()

    def pipe_movement(self):
        self.pipeUp = PipeUp(
            pos = (WINDOW_WIDTH + 50, randint(WINDOW_HEIGHT - 250, WINDOW_HEIGHT - 100)),
            groups = (self.all_sprites, self.pipe_sprites)
        )

        self.pipeDown = PipeDown(
            pos = (WINDOW_WIDTH + 50, randint(100, 250)),
            groups = (self.all_sprites, self.pipe_sprites)
        )

        self.trigger = InvisibleTrigger(
            pos = (WINDOW_WIDTH + 50, WINDOW_HEIGHT/2),
            groups = (self.all_sprites, self.trigger_sprites)
        )

    def pipe_collision(self):
        hits = pygame.sprite.spritecollide(self.player, self.pipe_sprites, False, pygame.sprite.collide_mask)
        
        if hits:
            pygame.quit()
            sys.exit()

    def display_score(self):
        score_surface = self.score_font.render(str(self.score_value), True, (255,255,255))
        score_rect = score_surface.get_frect()
        score_rect.center = (WINDOW_WIDTH/2, 100)


        self.display_surface.blit(score_surface, score_rect)

    def run(self):
        while self.running:
            dt = self.clock.tick(120) / 1000

            # event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == self.spawn_pipe_event:
                    self.pipe_movement()
        
            scored = pygame.sprite.spritecollide(self.player, self.trigger_sprites, False)
            if scored:
                self.score_value += len(scored)
                for trigger in scored:
                    trigger.kill()

            # update
            self.all_sprites.update(dt)
            self.floor_ceiling_collision()
            self.pipe_collision()

            self.display_surface.blit(self.bg_stretch, (0,0))
            self.all_sprites.draw(self.display_surface)
            self.display_score()

            pygame.display.update()

        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run()