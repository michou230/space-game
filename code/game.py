import pygame
from pathlib import Path
import random

base = Path(__file__).resolve().parent
rocket_path = base.parent / "images" / "player.png" 
star_path = base.parent / "images" / "star.png"
meteor_path = base.parent / "images" / "meteor.png"
laser_path = base.parent / "images" / "laser.png"

#general setup
pygame.init()
window_width, window_height = 1280, 600
screen = pygame.display.set_mode((window_width,window_height))
pygame.display.set_caption("SHOOTER")
running = True

#surface
surf = pygame.Surface((200,200))
surf.fill("indigo")

#image
rocket = pygame.image.load(rocket_path).convert_alpha()
rocket_rect = rocket.get_frect(center = (window_width/2,window_height/2))
pos = []
for i in range(20):
    pos.append((random.randint(0,window_width),(random.randint(0,window_height))))

meteor = pygame.image.load(meteor_path).convert_alpha()
meteor_rect = meteor.get_frect(center = (window_width/2 , window_height/2))

laser = pygame.image.load(laser_path).convert_alpha()
laser_rect = laser.get_frect(bottomleft = (20,window_height - 20))

rocket_movement = 1
speed = 1
while running:
    #event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #drawing the game
    screen.fill("purple")
    for i in pos:
        star = pygame.image.load(star_path).convert_alpha()
        screen.blit(star,i)
    screen.blit(meteor,meteor_rect)

    rocket_rect.left += speed * rocket_movement
    if rocket_rect.left < 0 or rocket_rect.right > window_width:
        rocket_movement *= -1
    
    screen.blit(laser,laser_rect)
    screen.blit(rocket,rocket_rect)
    pygame.display.update()
pygame.quit()