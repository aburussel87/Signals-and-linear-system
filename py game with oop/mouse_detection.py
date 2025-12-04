import pygame
from pygame.locals import *
import sys
import random

BLACK = (0, 0, 0)
windowWidth = 400
windowHeight = 400
frames_per_second = 30
ball_width_height = 100
n_pixels_move = 5

pygame.init()
window = pygame.display.set_mode((windowWidth, windowHeight))
clock = pygame.time.Clock()

# Load and scale the ball image
ballImage = pygame.image.load("/Users/aburussel/Documents/Signals and linear system/py game with oop/ball.png")
bounceSound = pygame.mixer.Sound("/Users/aburussel/Documents/Signals and linear system/py game with oop/ding-dong.mp3")
ballImage = pygame.transform.scale(ballImage, (ball_width_height, ball_width_height))

max_width = windowWidth - ball_width_height
max_height = windowHeight - ball_width_height

# Initial random position
ballX = random.randint(0, max_width)
ballY = random.randint(0, max_height)

#speed of ball movement
xballspeed = n_pixels_move
yballspeed = n_pixels_move

ballrect = pygame.Rect(ballX, ballY, ball_width_height, ball_width_height)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        ## Move ball to random position on mouse click if clicked within ball
        elif event.type == MOUSEBUTTONUP:
            if ballrect.collidepoint(event.pos):
                ballX = random.randint(0, max_width)
                ballY = random.randint(0, max_height)
                ballrect.topleft = (ballX, ballY)
                bounceSound.play()
        elif event.type == KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            elif event.key == pygame.K_LEFT:
                    ballX = max(0, ballX - n_pixels_move)
            elif event.key == pygame.K_RIGHT:
                    ballX = min(max_width, ballX + n_pixels_move)
            elif event.key == pygame.K_UP:
                    ballY = max(0, ballY - n_pixels_move)
            elif event.key == pygame.K_DOWN:
                    ballY = min(max_height, ballY + n_pixels_move)
            ballrect.topleft = (ballX, ballY)

    ## continuous movement when key is held
    keypressed = pygame.key.get_pressed()
    if keypressed[pygame.K_LEFT]:
            ballX = max(0, ballX - n_pixels_move)
            ballrect.topleft = (ballX, ballY)
    if keypressed[pygame.K_RIGHT]:
            ballX = min(max_width, ballX + n_pixels_move)
            ballrect.topleft = (ballX, ballY)
    if keypressed[pygame.K_UP]:
            ballY = max(0, ballY - n_pixels_move)
            ballrect.topleft = (ballX, ballY)
    if keypressed[pygame.K_DOWN]:
            ballY = min(max_height, ballY + n_pixels_move)
            ballrect.topleft = (ballX, ballY)

    # per frame actions
    if (ballX <= 0) or (ballX >= max_width):
        xballspeed = -xballspeed
    if (ballY <= 0) or (ballY >= max_height):
        yballspeed = -yballspeed
    ballX += xballspeed
    ballY += yballspeed
    ballrect.topleft = (ballX, ballY)

    window.fill(BLACK)
    window.blit(ballImage, ballrect)
    pygame.display.update()
    clock.tick(frames_per_second)
