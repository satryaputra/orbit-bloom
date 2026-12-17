from garden import Garden
from shot import Shot
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from logger import log_state, log_event
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Orbit Bloom")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    field = AsteroidField()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    garden = Garden()
    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        player.position.x %= SCREEN_WIDTH
        player.position.y %= SCREEN_HEIGHT
        garden.collect(player)
        if garden.blooms >= 5:
            banner = pygame.font.Font(None, 74).render("Garden in bloom!", True, "#82f4cf")
            screen.blit(banner, banner.get_rect(center=screen.get_rect().center))
            pygame.display.flip()
            pygame.time.wait(1800)
            return
        for body in (*shots, *asteroids):
            if not screen.get_rect().inflate(160, 160).collidepoint(body.position):
                body.kill()
        for rock in asteroids:
            if rock.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if rock.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    if screen.get_rect().collidepoint(rock.position):
                        garden.seeds.append(rock.position.copy())
                    rock.split()
                    break
        garden.draw(screen)
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
