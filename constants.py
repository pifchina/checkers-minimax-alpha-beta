import pygame

WIDTH=800
HEIGHT = 800
ROWS=8
COLS=8
SQUARE_SIZE=WIDTH//COLS
CROWN=pygame.transform.scale(pygame.image.load('assets/crown.png'),(44,25))
FILE_PATH="previous_moves.txt"

RED=(255,0,0)
WHITE=(255,255,255)
BLACK=(0,0,0)
BLUE=(0,0,255)
GREEN=(0,255,0)
TAN=(210,180,140)
