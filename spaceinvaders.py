import pygame
import os
pygame.font.init()
pygame.mixer.init()
pygame.init()

vl= 5
WIDTH= 900
HEIGHT=600
sswidth= 55
ssheight= 40
max_bullet=3
bullet_vl=3
YELLOW_HIT=pygame.USEREVENT +1
RED_HIT= pygame.USEREVENT+2


screen= pygame.display.set_mode((WIDTH,HEIGHT))
image= pygame.image.load("space2.png")
image=pygame.transform.scale(image,(WIDTH,HEIGHT))
red= pygame.image.load("red.png")
red=pygame.transform.scale(red,(sswidth,ssheight))
red_spaceship= pygame.transform.rotate(red,270)
yellow= pygame.image.load("yellow.png")
yellow=pygame.transform.scale(yellow,(sswidth,ssheight))
yellow_spaceship= pygame.transform.rotate(yellow,90)

healthf= pygame.font.SysFont("Arial",40)
winnerf= pygame.font.SysFont("Arial",100)
BORDER= pygame.Rect(WIDTH//2-5,0,10,HEIGHT)


def drawwindow(redr,yellowr,keys_pressed,red_bullet,yellow_bullet):
    
    screen.blit(image,(0,0))
    pygame.draw.rect(screen,"white",BORDER)
    screen.blit(red_spaceship,(redr.x,redr.y)) 
    screen.blit(yellow_spaceship,(yellowr.x,yellowr.y))  
    
    #healtht= healthf.render("Health",True,(0,0,0))
    #winntert= winnerf.render("Winner",True,(0,0,0))
    for bullet in red_bullet:
        pygame.draw.rect(screen,"red",bullet)
    for bullet in yellow_bullet:
        pygame.draw.rect(screen,"yellow",bullet)

    pygame.display.update()
    

def yellow_handle_movement(keys_pressed,yellowr):
    if keys_pressed[pygame.K_a] and yellowr.x-vl>0:
        yellowr.x-=vl
    if keys_pressed[pygame.K_d] and yellowr.x+vl+yellowr.width<BORDER.x:
        yellowr.x+=vl
    if keys_pressed[pygame.K_w] and yellowr.y-vl>0:
        yellowr.y-=vl
    if keys_pressed[pygame.K_s] and yellowr.y+vl+yellowr.height<HEIGHT-15:
        yellowr.y+=vl
    

def red_handle_movement(keys_pressed,redr):
    if keys_pressed[pygame.K_LEFT] and redr.x-vl>BORDER.x+BORDER.width :
        redr.x-=vl
    if keys_pressed[pygame.K_RIGHT] and redr.x+vl+redr.width<WIDTH:
        redr.x+=vl
    if keys_pressed[pygame.K_UP] and redr.y-vl>0:
        redr.y-=vl
    if keys_pressed[pygame.K_DOWN] and redr.y+vl+redr.height<HEIGHT-15:
        redr.y+=vl

def handle_bullet(red_bullet,yellow_bullet,redr,yellowr):
    for bullet in yellow_bullet:
        bullet.x+=bullet_vl
        if redr.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullet.remove(bullet)
        elif bullet.x>WIDTH:
            yellow_bullet.remove(bullet)

    for bullet in red_bullet:
        bullet.x-=bullet_vl
        if yellowr.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullet.remove(bullet)
        elif bullet.x<0:
            red_bullet.remove(bullet)
        
    




def main():

    red_bullet= []
    yellow_bullet= []
    red_health= 10
    yellow_health= 10

    redr= pygame.Rect(650,300,sswidth,ssheight)
    yellowr= pygame.Rect(200,300,sswidth,ssheight)
    while True:
        
        
        pygame.display.update()
        for event in pygame.event.get():
            if event.type== pygame.QUIT:
                pygame.quit()

            if event.type== pygame.KEYDOWN:
                if event.key== pygame.K_LCTRL and len(yellow_bullet)<max_bullet:
                    bullet= pygame.Rect(yellowr.x+yellowr.width,yellowr.y+yellowr.height//2-2,10,5)
                    yellow_bullet.append(bullet)
                
                if event.key== pygame.K_RCTRL and len(red_bullet)<max_bullet:
                    bullet= pygame.Rect(redr.x,redr.y+redr.height//2-2,10,5)
                    red_bullet.append(bullet)

            if event.type== RED_HIT:
                red_health=1
        keys_pressed=pygame.key.get_pressed()

        drawwindow(redr,yellowr,keys_pressed,red_bullet,yellow_bullet) 
        handle_bullet(red_bullet,yellow_bullet,redr,yellowr)
        yellow_handle_movement(keys_pressed,yellowr)
        red_handle_movement(keys_pressed,redr)
        #pygame.display.update()
main()
