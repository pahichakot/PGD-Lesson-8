#Match game
import pygame
pygame.font.init()

screen = pygame.display.set_mode((600, 600))
screen.fill("blue")

#Load image
candy_crush = pygame.image.load("candy_crush.jpg")
ludo = pygame.image.load("ludo.png")
subway_surfer = pygame.image.load("subway_surfer.png")
temple_run = pygame.image.load("temple_run.png")

#Blit image
screen.blit(subway_surfer, (150, 50))
screen.blit(ludo, (150, 180))
screen.blit(candy_crush, (150, 310))
screen.blit(temple_run, (150, 440))

#Write text
font = pygame.font.SysFont("Times New Roman", 36)

text1 = font.render("Ludo", True, (0,0,0))
screen.blit(text1, (350, 70))

text2 = font.render("Temple Run", True, (0,0,0))
screen.blit(text2, (350, 200))

text3 = font.render("Subway Surfer", True, (0,0,0))
screen.blit(text3, (350, 330))

text4 = font.render("Candy Crush", True, (0,0,0))
screen.blit(text4, (350, 460))

#Quit
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            pygame.draw.circle(screen, (0,0,0), pos, 10, 0)

            pygame.display.update()

        if event.type == pygame.MOUSEBUTTONUP:
            pos2 = pygame.mouse.get_pos()
            pygame.draw.circle(screen, (0,0,0), pos2, 10, 0)
            pygame.draw.line(screen, (0,0,0), pos, pos2, 5)

            pygame.display.update()

    pygame.display.update()