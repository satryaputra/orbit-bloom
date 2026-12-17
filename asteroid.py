import random
from logger import log_event
from constants import ASTEROID_MIN_RADIUS
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        points = [
            self.position + pygame.Vector2(self.radius * scale, 0).rotate(i * 36)
            for i, scale in enumerate((1, .78, .96, .88, 1, .8, .93, .82, .95, .9))
        ]
        pygame.draw.polygon(screen, "#542b51", points)
        pygame.draw.polygon(screen, "#ff9289", points, LINE_WIDTH)
        pygame.draw.lines(screen, "#b35b75", False, points[1:8:2], 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        for turn in (angle, -angle):
            child = Asteroid(*self.position, self.radius - ASTEROID_MIN_RADIUS)
            child.velocity = self.velocity.rotate(turn) * 1.2
