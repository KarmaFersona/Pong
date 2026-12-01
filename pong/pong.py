import pygame
import random
from sys import exit

pygame.init()

HEIGHT = 640
WIDTH = 480

screen = pygame.display.set_mode((HEIGHT,WIDTH))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
left_font = pygame.font.Font(None,80)
right_font = pygame.font.Font(None,80)
score_font = pygame.font.Font(None,80)

serves = [WIDTH/2, WIDTH/3, (WIDTH * 2) / 3]

score_one = 0
score_two = 0

Win_Con = 10

player1_x_position = 50
player1_y_position = 360

player2_x_position = 590
player2_y_position = 50

ball_x_position = 320
ball_y_position = 240
ball_mvmtX = 7
ball_mvmtY = 0
MAX_VEL = 5

collision_count = 0

background = pygame.Surface((HEIGHT, WIDTH)) 

player_rect1 = pygame.Rect(player1_x_position, player1_y_position, 15, 70)
player_rect2 = pygame.Rect(player2_x_position, player2_y_position, 15, 70)
ball_rect = pygame.Rect(ball_x_position, ball_y_position, 15, 15)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    text1_surface = left_font.render(f'{score_one}', True, 'White')
    text2_surface = right_font.render(f'{score_two}', True, 'White')

    screen.blit(background, (0, 0))    
    screen.blit(text1_surface, (220,30))
    screen.blit(text2_surface, (400,30))

    pygame.draw.rect(screen, 'White', player_rect1, 0)
    pygame.draw.rect(screen, 'White', player_rect2, 0)

    ball_rect.x -= ball_mvmtX 
    ball_rect.y += ball_mvmtY

    pygame.draw.rect(screen, 'White', ball_rect, 0)

    if ball_rect.x < -300:
        score_two += 1
        ball_rect.x = 320
        ball_rect.y = random.choice(serves)
        ball_mvmtX *= -1
        if player_rect2.y > 640/2:
            ball_mvmtY *= -1
        else:
            ball_mvmtY *= 1
    elif ball_rect.x > HEIGHT + 300:
        score_one += 1
        ball_rect.x = 320
        ball_rect.y = random.choice(serves)
        ball_mvmtX *= -1
        if player_rect1.y > 640/2:
            ball_mvmtY *= -1
        else:
            ball_mvmtY *= 1
    if score_one >= Win_Con:
        win_text = score_font.render("Player 1 Wins", True, 'White')
        screen.blit(win_text, (640//2 - win_text.get_width()//2, 480//2 - win_text.get_height()//2))
        pygame.display.update()
        pygame.time.delay(5000)

        player_rect1.x = 50
        player_rect2.x = 590
        player_rect1.y = 360
        player_rect2.y = 50 

        score_one = 0
        score_two = 0

    elif score_two >= Win_Con: 
        win_text = score_font.render("Player 2 Wins", True, 'White')
        screen.blit(win_text, (640//2 - win_text.get_width()//2, 480//2 - win_text.get_height()//2))
        pygame.display.update()
        pygame.time.delay(5000)

        player_rect1.x = 50
        player_rect2.x = 590
        player_rect1.y = 360
        player_rect2.y = 50

        score_one = 0
        score_two = 0

    for i in range(10, WIDTH, 40):
        pygame.draw.rect(screen, 'White', (HEIGHT//2 - 5, i, 10, 20))
        

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_rect1.y -= 8
    if keys[pygame.K_s]:
        player_rect1.y += 8
    
    if ball_rect.y > player_rect2.y + 0:
        player_rect2.y += 10
    if ball_rect.y < player_rect1.y - 0:
        player_rect2.y -= 10

    # if keys[pygame.K_UP]:
    #     player_rect2.y -= 8
    # if keys[pygame.K_DOWN]:
    #     player_rect2.y += 8

    if player_rect1.y > 410:
        player_rect1.y = 410
    if player_rect1.y < 0:
        player_rect1.y = 0
    if player_rect2.y > 410:
        player_rect2.y = 410
    if player_rect2.y < 0:
        player_rect2.y = 0

    if ball_rect.y >= WIDTH - 15:
        ball_mvmtY *= -1
    if ball_rect.y <= 0:
        ball_mvmtY *= -1
    
    if ball_mvmtX > 0:
         if ball_rect.colliderect(player_rect1):
            ball_mvmtX *= -1

            middle_y = player_rect1.y + 70 / 2
            y_diff = middle_y - ball_rect.y 
            reduction_factor = (70 / 2) / MAX_VEL
            ball_mvmtY = -1 *(y_diff / reduction_factor)
    else:
         if ball_rect.colliderect(player_rect2):
            ball_mvmtX *= -1

            middle_y = player_rect2.y + 70 / 2
            y_diff = middle_y - ball_rect.y 
            reduction_factor = (70 / 2) / MAX_VEL
            ball_mvmtY = -1 * (y_diff / reduction_factor)

    pygame.display.update()
    clock.tick(60)