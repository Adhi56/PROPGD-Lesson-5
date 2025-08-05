import pygame
import time

wid = 600
height = 600

pygame.init()
screen = pygame.display.set_mode((wid,height))
pygame.display.set_caption("Happy Birthday Animation.")

img1 = pygame.image.load("bg1.jpg")
image1 = pygame.transform.scale(img1,(wid,height))

img2 = pygame.image.load("bg2.jpg")
image2 = pygame.transform.scale(img2,(wid,height))

img3 = pygame.image.load("bg3.jpg")
image3 = pygame.transform.scale(img3,(wid,height))

img4 = pygame.image.load("bg4.jpg")
image4 = pygame.transform.scale(img4, (wid, height))

img5 = pygame.image.load("bg5.jpg")
image5 = pygame.transform.scale(img5, (wid,height))

img6 = pygame.image.load("bg6.jpg")
image6 = pygame.transform.scale(img6, (wid,height))



while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill((255,255,255))
    screen.blit(image1, (0,0))

    font = pygame.font.SysFont("Time New Roman", 72)

    txt1 = font.render("Happy", True, (0,0,0))
    txt2 = font.render("Birthday!", True, (0,0,0))

    screen.blit(txt1, (210,180))
    screen.blit(txt2, (160,264))

    pygame.display.update()
    time.sleep(3)


    screen.blit(image2, (0,0))

    font = pygame.font.SysFont("Times New Roman", 72)

    txt3 = font.render("Have a ", True ,(0,0,0))
    txt4 = font.render("Great Birthday", True, (0,0,0))

    screen.blit(txt3, (150,180))
    screen.blit(txt4, (150,300))

    pygame.display.update()
    time.sleep(3)

    screen.blit(image3, (0,0))

    font = pygame.font.SysFont("Times New Roman", 72)

    txt5 = font.render("Enjoy your Cake", True, (0,0,0))
    
    screen.blit(txt5, (75,50))

    pygame.display.update()
    time.sleep(3)

    screen.blit(image4, (0,0))

    font = pygame.font.SysFont("Times New Roman", 72)

    txt6 = font.render("Have Good", True,(0,0,0))
    txt7 = font.render("Wishes", True, (0,0,0))

    screen.blit(txt6, (25,200))
    screen.blit(txt7, (20,300))

    pygame.display.update()
    time.sleep(3)

    screen.blit(image5, (0,0))

    font = pygame.font.SysFont("Times New Roman", 72)

    txt8 = font.render("Have a", True, (0,0,0))
    txt9 = font.render("Good Day!", True, (0,0,0))

    screen.blit(txt8, (150,200))
    screen.blit(txt9, (150,300))

    pygame.display.update()
    time.sleep(3)

    screen.blit(image6, (0,0))

    font = pygame.font.SysFont("Times New Roman", 72)

    txt10 = font.render("Enjoy your Presents!", True, (0,0,0))

    screen.blit(txt10, (150,150))


    pygame.display.update()
    time.sleep(3)


    
