import pygame
import math

sh = 700
sw = 1600
lw = 1
pygame.init()
screen = pygame.display.set_mode((sw, sh))
pygame.display.set_caption("행성 시뮬레이터를 만들어서 큰1돈을 벌거야")
font_L = pygame.font.SysFont("Gulim", 50)
font_M = pygame.font.SysFont("Gulim", 25)
font_S = pygame.font.SysFont("Gulim", 15)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.draw.circle(screen, (200, 155, 110), (230, sh / 2), 224)
    screen.blit(font_L.render("목성/9시간 50분/", True, (255, 255, 255)), (50, sh / 2))
    pygame.draw.circle(screen, (220, 195, 140), (690, sh / 2), 189)
    screen.blit(font_L.render("토성/10시간 14분", True, (255, 255, 255)), (490, sh / 2))
    pygame.draw.circle(screen, (65, 115, 205), (1010, sh / 2), 78)
    screen.blit(font_M.render("해왕성/16시간 6분", True, (255, 255, 255)), (920, sh / 2))
    pygame.draw.circle(screen, (130, 210, 220), (1210, sh / 2), 81)
    screen.blit(font_M.render("천왕성/17시간 14분", True, (255, 255, 255)), (1100, 300))
    pygame.draw.line(screen, (255, 255, 255), (1350, 220), (1350, sh / 2), 1)
    pygame.draw.circle(screen, (0, 105, 148), (1350, sh / 2), 20)
    screen.blit(font_S.render("지구/23시간 56분 4초/365.25일", True, (255, 255, 255)), (1260, 200))
    pygame.draw.line(screen, (255, 255, 255), (1420, sh / 2), (1420, 500), 1)
    pygame.draw.circle(screen, (195, 85, 50), (1420, sh / 2), 10)
    screen.blit(font_S.render("화성/24시간 37분/1.9년", True, (255, 255, 255)), (1310, 510))
    pygame.draw.line(screen, (255, 255, 255), (1470, 190), (1470, sh / 2), 1)
    pygame.draw.circle(screen, (128, 128, 128), (1470, sh / 2), 7)
    screen.blit(font_S.render("수성/58일 15시간 30분/88일", True, (255, 255, 255)), (1420, 170))
    pygame.draw.line(screen, (255, 255, 255), (1520, sh / 2), (1520, 480), 1)    
    pygame.draw.circle(screen, (230, 195, 115), (1520, sh / 2), 19)
    screen.blit(font_S.render("금성/243일/225일", True, (255, 255, 255)), (1460, 490))
    pygame.display.update()

#종료 처리   
pygame.quit()