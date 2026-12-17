"""Run a repeatable keyboard playtest without taking over the desktop."""
from unittest.mock import patch
from collections import defaultdict
import pygame
from main import main


def controls():
    t = pygame.time.get_ticks()
    keys = defaultdict(bool)
    keys[pygame.K_d] = t < 450
    keys[pygame.K_a] = 500 < t < 650
    keys[pygame.K_w] = 700 < t < 1500
    keys[pygame.K_s] = 1600 < t < 1850
    keys[pygame.K_SPACE] = True
    return keys


with patch.object(pygame.key, "get_pressed", controls):
    main()
