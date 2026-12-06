from ast import main

import pygame
import sys
import random

#initialize pygame
pygame.init()

#game constants
SCREEN_WIDTH=800
SCREEN_HEIGHT=400
FPS=60

#colors(RGB)
WHITE=(255,255,255)
BLACK=(0,0,0)
SKY_BLUE=(135,206,235)
GREEN=(34,139,34)
RED=(220,20,60)
ORANGE=(255,140,0)

#setup display window
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Infinite Runner')
clock=pygame.time.Clock()
font=pygame.font.SysFont('Arial',30)
game_over_font=pygame.font.SysFont('Arial',50)

class Player:
    def __init__(self):
        self.width=40
        self.height=60
        self.x=100          
        self.y_floor=SCREEN_HEIGHT-110
        self.y=self.y_floor
        self.rect=pygame.Rect(self.x, self.y,self.width,self.height)

        #physics attributes
        self.velocity_y=0
        self.gravity=0.8
        self.jump_power=-16
        self.is_jumping=False

    def handle_input(self):
        keys=pygame.key.get_pressed()
        #jump only if on ground
        if (keys[pygame.K_SPACE]or keys[pygame.K_w])and not self.is_jumping:
            self.velocity_y+=self.gravity
            self.y+=self.velocity_y

            #prevent falling through the floor
            if self.y>=self.y_floor:
                self.y=self.y_floor
                self.velocity_y=0
                self.is_jumping=False

            #update hit box position
            self.rect.y=self.y

        def draw(self,surface):
            #draw player as an orange block
            pygame.draw.rect(surface,ORANGE,self.rect)

    class Obstacle:
        def __init__(self,speed):
            self.width=random.choice([30,40,50])
            self.height=random.choice([40,50,70])
            self.x=SCREEN_WIDTH+50
            self.y=SCREEN_HEIGHT-50-self.height
            self.rect=pygame.Rect(self.x,self.y,self.width,self.height)
            self.speed=speed

        def update(self):
            #move left towards the player
            self.x-=self.speed
            self.rect.x=self.x

        def draw(self,surface):
            #draw obstacle as a red block
            pygame.draw.rect(surface,RED,self.rect)

    def main():
        #game state variable
        player=Player()
        obtacles=[]

        #obstacle spawning timers
        spawn_timer=0
        spawn_cooldown=random.randint(60,120)  #frames between spawns

        score=0
        game_speed=7
        game_active=True

        #main game loop
        while True:
            #1.event handling
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            if event.type==pygame.KEYDOWN:
                #restart game if game over
                if event.key==pygame.K_r and not game_active:
                    main()

        if game_active:
            #2.player input & physics
            player.handle_input()
            player.update()

            #gradually increase game speed to add difficulty
            game_speed+=0.002

            #3.obstalce management & spawning
            spawn_timer+=1
            if spawn_timer>=spawn_cooldown:
                obstacles.append(Obstacle(game_speed))
                spawn_timer=0
                spawn_cooldown=random.randint(50,100)#reset with variance

            for obstacle in obstacles[:]:
                obstacle.update()

                #check for collision
                if player.rect.colliderect(obstacle.rect):
                    game_active=False

                #remove off-screen obstacles and increment score
                if obstacle.x+obstacle.width<0:
                    obstacles.remove(obstacle)
                    score+=1

        #4.rendering/drawing everthing
        screen.fill(SKY_BLUE) #background sky

        #draw moving floor environment
        pygame.draw.rect(screen,GREEN,(0,SCREEN_HEIGHT-50,SCREEN_WIDTH,50))

        #draw game entities
        player.draw(screen)
        for obstacle in obstacles:
            obstacle.draw(screen)

        #draw UI elements(score)
        score_surface=font.render(f'Score: {score}',True,BLACK)
        screen.blit(score_surface,(20,20))

        #draw game over overlay
        if not game_active:
            #dim window
            dim_surface=pygame.Surface((SCREEN_WIDTH,SCREEN_HEIGHT),pygame.SCRALPHA)
            dim_sufface.fill((0,0,0,150))
            screen.blit(dim_surface,(0,0))

            #display game over text
            go_text=game_over_font.render('GAME OVER',True,WHITE)
            restart_text=font.render("Press 'R' to restart or 'ESC' to quit",True,WHITE)

            screen.blit(go_text,(SCREEN_WIDTH//2-go_text.get_width()//2,SCREEN_HEIGHT//2-50))
            screen.blit(restart_text,(SCREEN_WIDTH//2-restart_text.get_width()//2,SCREEN_HEIGHT//2+20))

            #check for escape out of game loop
            keys=pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

        #update frame buffer
        pygame.display.flip()
        clock.tick(FPS)

if __name__=='__main__':
    main()