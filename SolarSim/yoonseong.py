import pygame
import math
from tongil import *

sw = 1600
sh = 1000
lw = 1
pygame.init()
screen = pygame.display.set_mode((sw, sh))
pygame.display.set_caption("행성 시뮬레이터를 만들어서 큰1돈을 벌거야")
font_XL = pygame.font.SysFont("malgungothic", font_size[0][1])
font_L = pygame.font.SysFont("malgungothic", font_size[1][1])
font_M = pygame.font.SysFont("malgungothic", font_size[2][1])
font_S = pygame.font.SysFont("malgungothic", font_size[3][1])

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    screen.blit(font_XL.render("태양계 행성들의 자전/공전 주기 비교", True, (255, 255, 255)), (0, 10))
    # screen.blit(font_M_G.render("수성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 0))
    # screen.blit(font_M_G.render("금성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 20))
    # screen.blit(font_M_G.render("화성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 40))
    # screen.blit(font_M_G.render("목성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 60))                
    # pygame.draw.rect(screen, (0, 255, 255), (1370, 120, 200, 80))
    # screen.blit(font_L.render("◀뒤로 가기", True, (255, 0, 0)), (1380, 140))
    pygame.draw.circle(screen, planets_color[4][1], (230, sh / 2), 224)
    screen.blit(font_XL.render("목성", True, (255, 255, 255)), (180, 490))
    screen.blit(font_L.render("9시간 50분/4,333.29일", True, (255, 255, 255)), (100, 730))
    pygame.draw.circle(screen, planets_color[5][1], (690, sh / 2), 189)
    screen.blit(font_XL.render("토성", True, (255, 255, 255)), (650, 490))
    screen.blit(font_L.render("10시간 14분/10,756.2일", True, (255, 255, 255)), (535, 700))
    pygame.draw.circle(screen, planets_color[7][1], (1010, sh / 2), 78)
    screen.blit(font_L.render("해왕성", True, (255, 255, 255)), (970, 490))
    screen.blit(font_M.render("16시간 6분/60,223.35일", True, (255, 255, 255)), (910, 580))
    pygame.draw.circle(screen, planets_color[6][1], (1210, sh / 2), 81)
    screen.blit(font_L.render("천왕성", True, (255, 255, 255)), (1165, 490))
    screen.blit(font_M.render("17시간 14분/30,707.49일", True, (255, 255, 255)), (1110, 390))
    pygame.draw.line(screen, line_color, (1350, sh / 2), (1350, 300), 1)
    pygame.draw.circle(screen, planets_color[2][1], (1350, sh / 2), 20)
    screen.blit(font_S.render("지구", True, (255, 255, 255)), (1335, 520))
    screen.blit(font_S.render("23시간 56분 4초/365.25일", True, (255, 255, 255)), (1260, 270))
    pygame.draw.circle(screen, planets_color[3][1], (1420, sh / 2), 10)
    screen.blit(font_S.render("화성/24시간 37분/1.9년", True, (255, 255, 255)), (1330, 680))
    pygame.draw.circle(screen, planets_color[0][1], (1470, sh / 2), 7)
    screen.blit(font_S.render("수성/58일 15시간 30분/88일", True, (255, 255, 255)), (1390, 320))  
    pygame.draw.circle(screen, planets_color[1][1], (1520, sh / 2), 19)
    screen.blit(font_S.render("금성/243일/225일", True, (255, 255, 255)), (1460, 640))
    pygame.display.update()

#종료 처리   
pygame.quit()