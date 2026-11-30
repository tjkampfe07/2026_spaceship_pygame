import pygame
from missle import Missle
from math import atan2, pi

class Spaceship(pygame.sprite.Sprite):
    def __init__ (self,x,y,missles, screen, lives):
        # get ships fp
        self.s1 = r'C:\Users\m293330\Documents\EW200_AY27\Final_Project\s1.png'
        self.s2 = r'C:\Users\m293330\Documents\EW200_AY27\Final_Project\s2.png'
        self.s3 = r'C:\Users\m293330\Documents\EW200_AY27\Final_Project\s3.png'
        
        self.image1 = pygame.transform.rotate(pygame.image.load(self.s1), 90)
        self.image2 = pygame.transform.rotate(pygame.image.load(self.s2), 90)
        self.image3 = pygame.transform.rotate(pygame.image.load(self.s3), 90)

        if lives >= 3:
            self.fp = self.s1
            self.og_image = self.image1
        elif lives == 2:
            self.fp = self.s2
            self.og_image = self.image2
        else:
            self.fp = self.s3
            self.og_image = self.image3
 
        self.image = self.og_image
        self.rect = self.image.get_rect()
        
        ship = pygame.image.load(self.fp)
        self.x = x
        self.y = y
        self.theta = 30
        self.speed = 15
        self.delta = 5
        self.missles = missles
        self.t_shot = 0 # the last time I shot a missle
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.laser = pygame.mixer.Sound('laser.mp3')
        
    def draw(self,screen):
        self.rect = self.image.get_rect(center=(self.x,self.y))
        self.image = pygame.transform.rotate(self.og_image,self.theta)
        self.new_image = pygame.transform.rotate(self.image,self.theta)
        self.rect = self.image.get_rect(center=(self.x,self.y))
        screen.blit(self.image, (self.rect))
        
    def shoot(self, screen):
        t_now = pygame.time.get_ticks()
        if t_now - self.t_shot > 200:
            new_missle = Missle(self.x,self.y,self.theta, screen)
            self.missles.add(new_missle)
            self.t_shot = t_now
            self.laser.play()
        else:
            print('Reloading')

        
    def update(self,screen, lives):
        if lives >= 3:
            self.fp = self.s1
            self.og_image = self.image1
        elif lives == 2:
            self.fp = self.s2
            self.og_image = self.image2
        else:
            self.fp = self.s3
            self.og_image = self.image3
            
        self.rect.center = (self.x, self.y)
        self.check_keys(screen)
        
        if self.x <= 0:
            self.vx = 0
            self.x = 5
        
        if self.x >= 16*64 - 5:
            self.vx = 0
            self.x = 16*64 - 5
        
        if self.y <= 0:
            self.vy = 0
            self.y = 5
            
        if self.y >= 12*64 - 5:
            self.vy = 0
            self.y = 12*64 - 5
            
        
    def check_mouse(self,e):
        if e.type == pygame.MOUSEMOTION:
            print(e.pos)
            delta_x = e.pos[0] - self.x
            delta_y = e.pos[1] - self.y
            phi = atan2(-delta_y, delta_x)
            self.theta = int(phi*180/pi)
            
            
    def check_keys(self, screen):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.y = self.y - 2
            print('UP')
        if keys[pygame.K_s]:
            self.y = self.y + 2
            print('DOWN')
        if keys[pygame.K_d]:
            self.x = self.x + 2
            print('RIGHT')
        if keys[pygame.K_a]:
            self.x = self.x - 2
            print('LEFT')
        if keys[pygame.K_SPACE]:
            self.shoot(screen)

            



    

