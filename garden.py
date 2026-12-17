"""Orbit Bloom's seed garden and night sky."""
import random
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class Garden:
    def __init__(self):
        self.seeds = []
        self.blooms = 0
        self.font = pygame.font.Font(None, 30)
        self.sky = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.sky.fill("#090f25")
        rng = random.Random(47)
        for _ in range(340):
            point = rng.randrange(SCREEN_WIDTH), rng.randrange(SCREEN_HEIGHT)
            pygame.draw.circle(self.sky, rng.choice(["#263454", "#43608b", "#8cafe0"]), point, 1)

    def collect(self, player):
        for seed in self.seeds[:]:
            if seed.distance_to(player.position) < player.radius + 14:
                self.seeds.remove(seed)
                self.blooms += 1

    def draw(self, screen):
        screen.blit(self.sky, (0, 0))
        for seed in self.seeds:
            for angle in range(0, 360, 60):
                offset = pygame.Vector2(0, 8).rotate(angle + pygame.time.get_ticks() / 30)
                pygame.draw.circle(screen, "#57e7bf", seed + offset, 5)
            pygame.draw.circle(screen, "#ffdf85", seed, 5)
        label = self.font.render(f"ORBIT BLOOM    /    {self.blooms} of 5 flowers", True, "#82f4cf")
        screen.blit(label, (24, 22))
        hint = self.font.render("A D  turn     W S  fly     SPACE  fire", True, "#a4b6dc")
        screen.blit(hint, (SCREEN_WIDTH - hint.get_width() - 24, 22))
