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
BUTTON_SIZE = (120, 60)
BUTTON_POSITIONS = [
    (28, 420),
    (190, 420),
    (352, 420),
    (28, 520),
    (190, 520),
    (352, 520),
]
NEXT_BUTTON_RECT = pygame.Rect(190, 620, 120, 60)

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
immagini_dir = os.path.join('assets', 'immagini')
file_risposte = open("assets/risposte.txt", "r")
risposte = [r.strip() for r in file_risposte.readlines()]

immagini_files = sorted(
    os.listdir(immagini_dir),
    key=lambda name: int(os.path.splitext(name)[0])
)
for filename in immagini_files:
    image = pygame.transform.scale(
        pygame.image.load(os.path.join(immagini_dir, filename)),
        (LAR_GRAF, LUN_GRAF)
    )
    correct_index = int(os.path.splitext(filename)[0]) - 1
    FUNZIONI.append((image, correct_index))

FONT = pygame.font.SysFont('Montserrat', 34, True)
FONT_VITTORIA = pygame.font.SysFont('Montserrat', 50, True)



def scelta_fun(FUNZIONI):
    funzione, correct_index = random.choice(FUNZIONI)
    correct_answer = risposte[correct_index]
    other_answers = [answer for i, answer in enumerate(risposte) if i != correct_index]
    options = random.sample(other_answers, 5)
    options.append(correct_answer)
    random.shuffle(options)
    correct_option_index = options.index(correct_answer)
    return funzione, correct_option_index, options


def get_answer_button_rects():
    return [pygame.Rect(x, y, *BUTTON_SIZE) for x, y in BUTTON_POSITIONS]



def draw_window(funzione, options, selected_index=None, popup_message=None, popup_color=None):

    WIN.blit(SPACE, (0,0))

    WIN.blit(funzione, (50,10))
    
    answer_rects = get_answer_button_rects()

    for rect in answer_rects:
        pygame.draw.rect(WIN, ROSSO, rect, 0, 5)
    pygame.draw.rect(WIN, ROSSO, NEXT_BUTTON_RECT, 0, 5)

    for label, rect in zip(options, answer_rects):
        text_surface = FONT.render(label, 1, BIANCO)
        WIN.blit(text_surface, (rect.x + 60 - text_surface.get_width() // 2,
                                rect.y + 30 - text_surface.get_height() // 2))

    if selected_index is not None and 0 <= selected_index < len(answer_rects):
        pygame.draw.rect(WIN, BIANCO, answer_rects[selected_index], 4, 5)

    next_text = FONT.render('Prossima', 1, BIANCO)
    WIN.blit(next_text, (NEXT_BUTTON_RECT.x + 60 - next_text.get_width() // 2,
                         NEXT_BUTTON_RECT.y + 30 - next_text.get_height() // 2))

    if popup_message:
        popup_surf = FONT.render(popup_message, 1, popup_color or BIANCO)
        popup_rect = popup_surf.get_rect(center=(WIDTH // 2, 360))
        bg_rect = popup_rect.inflate(24, 24)
        pygame.draw.rect(WIN, NERO, bg_rect)
        pygame.draw.rect(WIN, popup_color or BIANCO, bg_rect, 3)
        WIN.blit(popup_surf, popup_rect)

    pygame.display.update()


def main():
    fun = pygame.Rect(100, 50, LAR_GRAF, LUN_GRAF)



    winningtext=''


    funzione, correct_option_index, options = scelta_fun(FUNZIONI)
    selected_index = None
    popup_message = None
    popup_color = None
    popup_start = 0

    clock = pygame.time.Clock()
    run = True
    while run:


        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, rect in enumerate(get_answer_button_rects()):
                    if rect.collidepoint(event.pos):
                        selected_index = i
                        if i == correct_option_index:
                            popup_message = 'RIGHT'
                            popup_color = VERDE
                        else:
                            popup_message = 'WRONG'
                            popup_color = ROSSO
                        popup_start = pygame.time.get_ticks()
                        break
                if NEXT_BUTTON_RECT.collidepoint(event.pos):
                    funzione, correct_option_index, options = scelta_fun(FUNZIONI)
                    selected_index = None
                    popup_message = None
                    popup_color = None

        if popup_message and pygame.time.get_ticks() - popup_start > 1000:
            popup_message = None
            popup_color = None

        key_pressed = pygame.key.get_pressed()
        mouse_pressed = pygame.mouse.get_pressed()
        mouse_pos = pygame.mouse.get_pos()
        
        draw_window(funzione, options, selected_index, popup_message, popup_color)




main()
