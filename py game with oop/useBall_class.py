import pygame
from pygame.locals import *
import sys
from Ball_Class import *

Black = (0,0,0)
window_width = 640
window_height = 480
frames_per_second = 30

pygame.init()
window = pygame.display.set_mode((window_width,window_height))
clock = pygame.time.Clock()

Ball_objects = []

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                Ball_object = Ball(window, window_width, window_height)
                Ball_objects.append(Ball_object)
    for ball in Ball_objects:
        ball.update()
    window.fill(Black)

    for ball in Ball_objects:
        ball.draw()
    
    pygame.display.update()
    clock.tick(frames_per_second)

    
