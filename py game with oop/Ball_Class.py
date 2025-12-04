import pygame
import random
from pygame.locals import *

class Ball:
    def __init__(self, window, windowWidth, windowHeight):
        self.window = window
        self.windowWidth = windowWidth
        self.windowHeight = windowHeight
        
        # Load image
        self.image = pygame.image.load("/Users/aburussel/Documents/Signals and linear system/py game with oop/ball.png")
        self.image = pygame.transform.scale(self.image, (100, 100))

        rect = self.image.get_rect()
        
        self.width = rect.width
        self.height = rect.height
        
        # Max allowed position
        self.maxWidth = windowWidth - self.width
        self.maxHeight = windowHeight - self.height

        # Random position
        self.x = random.randint(0, self.maxWidth)
        self.y = random.randint(0, self.maxHeight)

        # Random speed
        speedList = [-4, -3, -2, -1, 1, 2, 3, 4]
        self.xSpeed = random.choice(speedList)
        self.ySpeed = random.choice(speedList)

    def update(self):
        # Move ball
        self.x += self.xSpeed
        self.y += self.ySpeed
        
        # Bounce on left/right walls
        if self.x < 0 or self.x > self.maxWidth:
            self.xSpeed = -self.xSpeed

        # Bounce on top/bottom walls
        if self.y < 0 or self.y > self.maxHeight:
            self.ySpeed = -self.ySpeed

    def draw(self):
        self.window.blit(self.image, (self.x, self.y))
