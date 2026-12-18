import pygame
import math
from tongil import *

sw = 1600
sh = 1000
lw = 1
ps = 120
pygame.init()
screen = pygame.display.set_mode((sw, sh))
pygame.display.set_caption(title)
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
    # pygame.draw.rect(screen, (0, 255, 255), (1370, 120, 200, 60))
    # screen.blit(font_L.render("◀뒤로 가기", True, (255, 0, 0)), (1360, 140))
    pygame.draw.circle(screen, planets_color[4][1], (200, 200), ps)
    screen.blit(font_XL.render("목성", True, (255, 255, 255)), (150, 170))
    screen.blit(font_L.render("자전 주기: 9시간 50분", True, (255, 255, 255)), (40, 320))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (40, 360))
    pygame.draw.circle(screen, planets_color[5][1], (560, 200), ps)
    screen.blit(font_XL.render("토성", True, (255, 255, 255)), (510, 170))
    screen.blit(font_L.render("자전 주기: 10시간 14분", True, (255, 255, 255)), (400, 320))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (400, 360))
    pygame.draw.circle(screen, planets_color[7][1], (920, 200), ps)
    screen.blit(font_XL.render("해왕성", True, (255, 255, 255)), (850, 170))
    screen.blit(font_L.render("자전 주기: 16시간 6분", True, (255, 255, 255)), (740, 320))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (740, 360))
    pygame.draw.circle(screen, planets_color[6][1], (1260, 200), ps)
    screen.blit(font_XL.render("천왕성", True, (255, 255, 255)), (1210, 170))
    screen.blit(font_L.render("자전 주기: 17시간 14분", True, (255, 255, 255)), (1100, 320))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (1100, 360))
    pygame.draw.circle(screen, planets_color[2][1], (200, 600), ps)
    screen.blit(font_XL.render("지구", True, (255, 255, 255)), (150, 570)) 
    screen.blit(font_L.render("자전 주기: 23시간 56분 4초", True, (255, 255, 255)), (40, 720))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (40, 760))
    pygame.draw.circle(screen, planets_color[3][1], (560, 600), ps)
    screen.blit(font_XL.render("화성", True, (255, 255, 255)), (510, 570))
    screen.blit(font_L.render("자전 주기: 24시간 37분", True, (255, 255, 255)), (410, 720))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (410, 760))
    pygame.draw.circle(screen, planets_color[0][1], (920, 600),ps)
    screen.blit(font_XL.render("수성", True, (255, 255, 255)), (860, 570))   
    screen.blit(font_L.render("자전 주기: 58일 15시간 30분", True, (255, 255, 255)), (740, 720))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (740, 760)) 
    pygame.draw.circle(screen, planets_color[1][1], (1260, 600), ps)
    screen.blit(font_XL.render("금성", True, (255, 255, 255)), (1220, 570))#    
    screen.blit(font_L.render("자전 주기: 243.02일", True, (255, 255, 255)), (1120, 720))
    screen.blit(font_L.render("공전 주기: 9시간 50분", True, (255, 255, 255)), (1120, 760))
    pygame.display.update()

#종료 처리   
pygame.quit()