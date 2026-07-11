import pygame
pygame.init()

screen = pygame.display.set_mode((600,600))
screen.fill((144,188,143))
pygame.display.update()

subwaysurfer = pygame.image.load('subwaysurfers.png')
screen.blit(subwaysurfer,(150,50))

tempalrun = pygame.image.load('tempalrun.png')
screen.blit(tempalrun, (150, 150))

candycrush = pygame.image.load('candycrush.jpg')
screen.blit(candycrush, (150, 250))

ludo = pygame.image.load('ludo.png')
screen.blit(ludo, (150,350))

font = pygame.font.SysFont("Times New, Roman", 36)

text1 = font.render("Ludo", True, (0,0,0))
screen.blit(text1,(350, 70))

text2 = font.render("Candy rush", True, (0,0,0))
screen.blit(text2,(350, 170))

text3 = font.render("Subwaysurfer", True, (0,0,0))
screen.blit(text3,(350, 270))

text4 = font.render("Tempalrun", True, (0,0,0))
screen.blit(text4, (350, 370))

pygame.display.update()

while True:
    event=pygame.event.poll()


    if event.type == pygame.MOUSEBUTTONDOWN:
        pos = pygame.mouse.get_pos()
        pygame.draw.circle(screen,(0,0,0), pos, 10,0)
        pygame.display.update()

    if event.type == pygame.MOUSEBUTTONUP:
        pos1 = pygame.mouse.get_pos()
        pygame.draw.circle(screen,(0,0,0), pos1,10,0)
        pygame.draw.line(screen,(0,0,0), pos, pos1, 5)
        pygame.display.update()