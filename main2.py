#Match game
import pygame
pygame.font.init()

screen = pygame.display.set_mode((600, 600))
screen.fill("blue")

#Load image
kotlc_exile = pygame.image.load("kotlc_exile.jpg")
chamber_of_secrets = pygame.image.load("chamber_of_secrets.png")
thunderhead = pygame.image.load("thunderhead.jpg")
wof_moon_rising = pygame.image.load("wof_moon_rising.jpg")
messenger = pygame.image.load("messenger.png")
rowling = pygame.image.load("rowling.png")
shusterman = pygame.image.load("shusterman.png")
sutherland = pygame.image.load("sutherland.jpg")

#Blit image
screen.blit(thunderhead, (150, 50))
screen.blit(chamber_of_secrets, (150, 180))
screen.blit(kotlc_exile, (150, 310))
screen.blit(wof_moon_rising, (150, 440))
screen.blit(sutherland, (350, 70))
screen.blit(shusterman, (350, 200))
screen.blit(messenger, (350, 330))
screen.blit(rowling, (350, 460))

matches = [thunderhead, shusterman, chamber_of_secrets, rowling, kotlc_exile, messenger, wof_moon_rising, sutherland]

#Quit
while True:
    score = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            circle1 = pygame.draw.circle(screen, (0,0,0), pos, 10, 0)

            pygame.display.update()

        if event.type == pygame.MOUSEBUTTONUP:
            pos2 = pygame.mouse.get_pos()
            circle2 = pygame.draw.circle(screen, (0,0,0), pos2, 10, 0)
            pygame.draw.line(screen, (0,0,0), pos, pos2, 5)
            pygame.display.update()

            score = 0

            if circle1.x > 150 and circle1.x < 240 and circle1.y > 50 and circle1.y < 240 and circle2.x > 350 and circle2.x < 440 and circle2.y > 200 and circle2.y < 90:
                score = score + 1
            elif circle1.x > 150 and circle1.x < 240 and circle1.y > 180 and circle1.y < 272 and circle2.x > 350 and circle2.x < 440 and circle2.y > 460 and circle2.y < 549:
                score = score + 1            
            elif circle1.x > 150 and circle1.x < 240 and circle1.y > 310 and circle1.y < 400 and circle2.x > 350 and circle2.x < 440 and circle2.y > 330 and circle2.y < 420:
                score = score + 1        
            elif circle1.x > 150 and circle1.x < 240 and circle1.y > 440 and circle1.y < 530 and circle2.x > 350 and circle2.x < 440 and circle2.y > 70 and circle2.y < 160:
                score = score + 1        
    pygame.display.update()

    total_points = score

    font = pygame.font.SysFont("Times New Roman", 36)

    final_score = font.render(f"Score : {total_points} out of 4", True, (0,0,0))
    #final_score = font.render("Score : 4 out of 4", True, (0,0,0))
    screen.blit(final_score, (20, 20))

    pygame.display.update()
