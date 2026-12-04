import pygame
import math

sw = 1600
sh = 1000
lw = 1
pygame.init()
screen = pygame.display.set_mode((sw, sh))
pygame.display.set_caption("행성 시뮬레이터를 만들어서 큰1돈을 벌거야")
font_XL = pygame.font.SysFont("Gungsuh", 52)
font_L = pygame.font.SysFont("Gulim", 35)
font_M = pygame.font.SysFont("Gulim", 20)
font_M_G = pygame.font.SysFont("Gungsuh", 20)
font_S = pygame.font.SysFont("Gulim", 15)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    screen.blit(font_XL.render("태양계 행성들의 자전/공전 주기 비교", True, (255, 255, 255)), (0, 10))
    screen.blit(font_M_G.render("수성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 0))
    screen.blit(font_M_G.render("금성에 있으면: 지구보다 하루가 58.81배로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 20))
    screen.blit(font_M_G.render("화성에 있으면: 지구보다 하루가 58.81배로로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 40))
    screen.blit(font_M_G.render("목성에 있으면: 지구보다 하루가 58.81배로로 가고 나이를 4.15배의 속도로 먹음", True, (255, 255, 255)), (900, 40))                
    pygame.draw.circle(screen, (200, 155, 110), (230, sh / 2), 224)
    screen.blit(font_L.render("목성/9시간 50분/4,333.29일", True, (255, 255, 255)), (0, 490))
    pygame.draw.line(screen, (255, 255, 255), (690, sh / 2), (690, 790), 1)
    pygame.draw.circle(screen, (220, 195, 140), (690, sh / 2), 189)
    screen.blit(font_L.render("토성/10시간 14분/10,756.2일", True, (255, 255, 255)), (450, 810))
    pygame.draw.line(screen, (255, 255, 255), (1010, sh / 2), (1010, 730), 1)
    pygame.draw.circle(screen, (65, 115, 205), (1010, sh / 2), 78)
    screen.blit(font_M.render("해왕성/16시간 6분/60,223.35일", True, (255, 255, 255)), (880, 750))
    pygame.draw.line(screen, (255, 255, 255), (1210, sh / 2), (1210, 780), 1)
    pygame.draw.circle(screen, (130, 210, 220), (1210, sh / 2), 81)
    screen.blit(font_M.render("천왕성/17시간 14분/30,707.49일", True, (255, 255, 255)), (1070, 790))
    pygame.draw.line(screen, (255, 255, 255), (1350, 390), (1350, sh / 2), 1)
    pygame.draw.circle(screen, (0, 105, 148), (1350, sh / 2), 20)
    screen.blit(font_S.render("지구/23시간 56분 4초/365.25일", True, (255, 255, 255)), (1260, 370))
    pygame.draw.line(screen, (255, 255, 255), (1420, sh / 2), (1420, 660), 1)
    pygame.draw.circle(screen, (195, 85, 50), (1420, sh / 2), 10)
    screen.blit(font_S.render("화성/24시간 37분/1.9년", True, (255, 255, 255)), (1330, 680))
    pygame.draw.line(screen, (255, 255, 255), (1470, 340), (1470, sh / 2), 1)
    pygame.draw.circle(screen, (128, 128, 128), (1470, sh / 2), 7)
    screen.blit(font_S.render("수성/58일 15시간 30분/88일", True, (255, 255, 255)), (1390, 320))
    pygame.draw.line(screen, (255, 255, 255), (1520, sh / 2), (1520, 630), 1)    
    pygame.draw.circle(screen, (230, 195, 115), (1520, sh / 2), 19)
    screen.blit(font_S.render("금성/243일/225일", True, (255, 255, 255)), (1460, 640))
    pygame.display.update()

#종료 처리   
pygame.quit()