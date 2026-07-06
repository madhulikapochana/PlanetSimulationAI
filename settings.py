import math
import pygame

pygame.init()


#set up window
WIDTH, HEIGHT = 800, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Simulation")

YELLOW = (255, 255, 0)
BLUE = (100, 149, 237)
RED = (188, 39, 50)
DARK_GREY = (80, 78, 81)
WHITE = (255, 255, 255)
GLOW_RED = (255, 49, 49)
GLOW_BLUE = (4, 217, 255)
GLOW_YELLOW = (255, 255, 150)
GLOW_GREY = (180, 180, 180)
GLOW_WHITE = (200, 255, 255)
FONT = pygame.font.SysFont("consolas", 16)
BOLD_FONT = pygame.font.SysFont("consolas", 16, bold=True)
