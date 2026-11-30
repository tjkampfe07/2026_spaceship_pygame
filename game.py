import pygame
from spaceship import Spaceship
from missle import Missle
from rock import Rock
from helper_final import Title
from random import randint

pygame.init()
clock = pygame.time.Clock()

TS = 64
WIDTH = 16*TS
HEIGHT = 12*TS
SIZE = (WIDTH, HEIGHT)

title = Title(WIDTH/2, HEIGHT/2-50)

screen = pygame.display.set_mode(SIZE)

# get bg
bg = pygame.Surface(SIZE,pygame.SRCALPHA)
bg.fill((0,150,200))

missles = pygame.sprite.Group()

# set starting lives
lives = 3

USS_Enterprise = Spaceship(WIDTH/2,HEIGHT/2, missles, screen, lives)
running = 1

# make space bg
space_fp = r'C:\Users\m293330\Documents\EW200_AY27\Final_Project\skybox-space-galaxy.png'
space_surf = pygame.image.load(space_fp)
space_surf = pygame.transform.rotozoom(space_surf,0,0.5)

rocks = pygame.sprite.Group()
num_rocks = [10]
for i in range(num_rocks[0]):
    rocks.add(Rock(SIZE,num_rocks, screen, USS_Enterprise))
    
    
score = 0

# track and load hearts
heart_rect = None
# load hearts png
hearts = pygame.image.load('heart.png')
hearts = pygame.transform.scale(hearts, (40,40))

# create text file for hs
try:
    with open('highscore.txt', 'r') as file:
        high_score = int(file.read())
    # if no hs
except FileNotFoundError:
    high_score = 0
    
pygame.font.init()
f = pygame.font.Font(size=50)


# intro screen loop
running = 1
while running:
    screen.blit(bg,(0,0))
    title.draw(screen)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
        if e.type == pygame.KEYDOWN:
            running = 0
            
# define start time
start_t = pygame.time.get_ticks()
running = 1

# loop music
pygame.mixer.music.load('gamemusic.mp3')
pygame.mixer.music.set_volume(0.2)
# set play to -1 to play indefinitely
pygame.mixer.music.play(-1)

# main game loop
while running:
    clock.tick(60)
    # blit bg
    screen.blit(bg,(0,0))
    screen.blit(space_surf,(-500,-100))
    
    #draw Enterprise
    USS_Enterprise.draw(screen)
    for m in missles:
        m.update()
        m.draw(screen)
    
    rocks.update()
    
    # add extra astroid every 2 seconds
    seconds = int((pygame.time.get_ticks() - start_t)/1000)
    max_rocks = 10 + int(seconds/2)
    # set rock spawn speed over t in ms
    speed = 1 + (seconds/20)
    
    if len(rocks) < max_rocks:
        rocks.add(Rock(SIZE, num_rocks, screen, USS_Enterprise, speed))
        
    rocks.draw(screen)  
    
    # score displayed in main game
    score_surface = f.render(f'Score: {score}', 1, (255,255,255))
    screen.blit(score_surface, (25, 50))
    
    # high score displayed in main game
    hs_surface = f.render(f'High Score: {high_score}', 1, (255, 255, 255))
    screen.blit(hs_surface, (25, 20))
    
    # display lives in top right with heart png
    for i in range(lives):
        screen.blit(hearts, (SIZE[0] - 60 - (i*45), 20))
    
    # spawn a floating heart as a powerup 
    if heart_rect is None and randint(1,1800) == 1:
        heart_rect = hearts.get_rect(center=(randint(50, SIZE[0] - 50), randint(50, SIZE[1]-50)))
    # heart powerup
    if heart_rect:
        screen.blit(hearts, heart_rect)
        if USS_Enterprise.rect.colliderect(heart_rect):
            # add a live if ship collides with heart
            lives = lives + 1
            heart_rect = None
            
            
    pygame.display.flip()
    
    collided_rocks = pygame.sprite.groupcollide(missles,rocks,1,0)
    
    for k, v in collided_rocks.items():
        for r in v:
            if score < 100: 
                if not r.exploded:  
                    r.explode()
                    score += 1
            elif score < 1000:
                if not r.exploded:
                    r.explode()
                    score += 10
            elif score >= 1000:
                if not r.exploded:
                    r.explode()
                    score += 100
    
    # update ship with lives
    USS_Enterprise.update(screen, lives)
    
    events = pygame.event.get()        

    for e in events:
        # leave while loop
        if e.type == pygame.QUIT:
            running = 0
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_q:
                running = 0
        USS_Enterprise.check_mouse(e)
        
    # add collide_mask to see exactly when enterprise touches rocks
    
    hit_rocks = pygame.sprite.spritecollide(USS_Enterprise, rocks, 0, pygame.sprite.collide_mask)
    for r in hit_rocks:
        if not r.exploded:
            r.explode()
            lives = lives - 1
            if lives <= 0:
                running = 0          

if score > high_score:
    high_score = score
    with open('highscore.txt', 'w') as file:
        file.write(str(high_score))
        
# game over loop bringing score and hs to screen
title.game_over(score, high_score)

# End game loop
bg.fill((255,0,0))
running = 1
while running:
    # blit bg
    screen.blit(bg,(0,0))
    title.draw(screen)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
        if e.type == pygame.KEYDOWN:
            running=0

pygame.quit()

