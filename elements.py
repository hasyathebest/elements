import pygame

pygame.init()

imjload=pygame.image.load("man.jpg")
image=pygame.transform.scale(imjload, (300, 300))
screen=pygame.display.set_mode((640,480))
textsurface=font.render("my first game screen", True, (58,58,58))
done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(image, (100, 100))
    screen.blit(textsurface, (50,50))
    pygame.draw.rect(screen, (255,0,0), pygame.Rect(40,40,60,60))
    pygame.display.flip()
        

