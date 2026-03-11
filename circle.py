import pygame

pygame.init()

WIDTH=800
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption ("the moving circle")


running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
         running=False

    screen.fill((0,0,0))
    center_x = WIDTH// 2
    center_y = HEIGHT// 2

    pygame.draw.circle(screen,(255,0,0),(center_x,center_y),50)
    pygame.display.update()





pygame.quit()

