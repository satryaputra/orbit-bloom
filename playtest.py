"""Exercise the real game loop with a repeatable encounter."""
import pygame
from collections import defaultdict
from unittest.mock import patch
import main


class Encounter(main.AsteroidField):
    def __init__(self):
        super().__init__()
        self.spawn(60, pygame.Vector2(640, 680), pygame.Vector2(0, -100))


def controls():
    keys = defaultdict(bool)
    keys[pygame.K_SPACE] = True
    return keys


with patch.object(main, "AsteroidField", Encounter), patch.object(
    pygame.key, "get_pressed", controls
):
    main.main()
