import pygame
from config import *
import color

def create_road(screen):
    # Menggambar aspal dan marka untuk ketiga lintasan
    for y_pos in LANE_YS:
        # Aspal jalan
        pygame.draw.rect(screen, color.ROAD_DARK, (0, y_pos - 20, SCREEN_SIZE[0], 75))
        # Garis tepi jalan raya
        pygame.draw.line(screen, color.WHITE, (0, y_pos - 20), (SCREEN_SIZE[0], y_pos - 20), 2)
        pygame.draw.line(screen, color.WHITE, (0, y_pos + 55), (SCREEN_SIZE[0], y_pos + 55), 2)
        
        # # Marka jalan putus-putus
        # for x in range(0, SCREEN_SIZE[0], 50):
        #     pygame.draw.line(screen, color.YELLOW, (x, y_pos + 15), (x + 25, y_pos + 15), 2)