import pygame
import sys
import os
import random
from pygame.constants import K_LEFT, KEYDOWN, K_w
pygame.init()
pygame.mixer.init()
pygame.font.init()
#COSTANTI:
WIDTH, HEIGHT = 500, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Grafici")
LAR_GRAF,LUN_GRAF = 400,400


FPS = 120
BORDO = pygame.Rect(WIDTH//2-5, 0, 6, HEIGHT)

BIANCO = (255,255,255)
NERO = (0,0,0)
ROSSO = (255,0,0)
GIALLO = (255,255,0)
VERDE = (1,157,49)
ARANCIONE = (194,90,2)


FUNZIONI = []
SPACE = pygame.transform.scale(pygame.image.load (os.path.join('assets', 'space.png')), (WIDTH, HEIGHT))
num_immagini = os.path.join('assets')
file_risposte = open("assets/risposte.txt", "r")
risposte = file_risposte.readlines()


for c in range(1,len(num_immagini)):
    c = str(c) + ".png"
    FUNZIONI.append(pygame.transform.scale(pygame.image.load (os.path.join('assets', 'immagini', c)), (LAR_GRAF,LUN_GRAF)))

FONT = pygame.font.SysFont('Montserrat', 34, True)
FONT_VITTORIA = pygame.font.SysFont('Montserrat', 50, True)



def scelta_fun(FUNZIONI):
    x = random.randint(0, len(FUNZIONI)-1)
    funzione = FUNZIONI[x]
    return funzione

'''def buttons():
    for c in risposte:
        pygame.draw.rect(WIN, BIANCO, (30, 370, 70, 50))
        

'''


def draw_window(funzione ):

    WIN.blit(SPACE, (0,0))


    WIN.blit(funzione, (50,10))
    

    pygame.draw.rect(WIN, ROSSO, (28, 420, 120, 60), 0, 5)
    pygame.draw.rect(WIN, ROSSO, (190, 420, 120, 60),0,5)
    pygame.draw.rect(WIN, ROSSO, (352, 420, 120, 60),0,5)
    pygame.draw.rect(WIN, ROSSO, (28, 520, 120, 60),0,5)
    pygame.draw.rect(WIN, ROSSO, (190, 520, 120, 60),0,5)
    pygame.draw.rect(WIN, ROSSO, (352, 520, 120, 60),0,5)
    pygame.draw.rect(WIN, ROSSO, (190, 620, 120, 60),0,5)

    pygame.display.update()

'''def click(key_pressed,yellow):
    if key_pressed[pygame.K_a] and yellow.x>0:         #nave gialla va a sinistra
        yellow.x -= VEL

    if key_pressed[pygame.K_d] and yellow.x<WIDTH/2-55:         #nave gialla va a destra
        yellow.x += VEL

    if key_pressed[pygame.K_w] and yellow.y>0:         #nave gialla va su
        yellow.y -= VEL

    if key_pressed[pygame.K_s] and yellow.y < HEIGHT-55:         #nave gialla va giu
        yellow.y += VEL

def movimento_red(key_pressed,red):
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_LEFT] and red.x > WIDTH/2+10:         #nave rossa va a sinistra
            red.x -= VEL

    if key_pressed[pygame.K_RIGHT] and red.x<WIDTH-45:         #nave rossa va a destra
            red.x += VEL

    if key_pressed[pygame.K_UP] and red.y > 0:         #nave rossa va su
            red.y -= VEL

    if key_pressed[pygame.K_DOWN] and red.y < HEIGHT-55:         #nave rossa va giu
            red.y += VEL

def gestione_collisioni(yellow_bullets, red_bullets, yellow, red): #farà muovere i bullets, controllare le collisioni e far sparire i bullets se escono dallo schermo

    for bullet in yellow_bullets:
        bullet.x += BULLET_VEL
        if red.colliderect(bullet) or bullet.x > 900:
            yellow_bullets.remove(bullet)
            if red.colliderect(bullet):
                AUDIO_HIT.play()
                pygame.event.post(pygame.event.Event(RED_HIT))


    for bullet in red_bullets:
            bullet.x -= BULLET_VEL
            if yellow.colliderect(bullet) or bullet.x <0:
                red_bullets.remove(bullet)
                if yellow.colliderect(bullet):
                    AUDIO_HIT.play()
                    pygame.event.post(pygame.event.Event(YELLOW_HIT))

def vittoria(winningtext, COLORE):
    txt = FONT_VITTORIA.render(winningtext, 1, COLORE)
    restart = FONT.render("Per rigiocare premi SPAZIO", 1, BIANCO)
    WIN.blit(txt, (WIDTH//2- txt.get_width()//2 , HEIGHT//2 - txt.get_width()//5 ))
    WIN.blit(restart, (275,220))
    pygame.display.update()
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == KEYDOWN:
                if event.key == pygame.K_SPACE:
                    main()

'''


def main():
    fun = pygame.Rect(100, 50, LAR_GRAF, LUN_GRAF)



    winningtext=''


    funzione=scelta_fun(FUNZIONI)

    clock = pygame.time.Clock()
    run = True
    while run:


        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                sys.exit()

            


        key_pressed = pygame.key.get_pressed()
        mouse_pressed = pygame.mouse.get_pressed()
        mouse_pos = pygame.mouse.get_pos()

        '''gestione_collisioni(yellow_bullets, red_bullets, yellow, red)'''
        
        draw_window(funzione)


        '''if redlife <= 0:
            redlife = 0
            winningtext = 'HA VINTO IL GIALLO'
            COLORE = GIALLO
            vittoria(winningtext, COLORE)
            break



        if yellowlife <= 0:
            yellowlife = 0
            winningtext = 'HA VINTO IL ROSSO'
            COLORE = ROSSO
            vittoria(winningtext, COLORE)
            break'''






main()
