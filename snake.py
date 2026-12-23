import pygame
import time

pygame.init()

pink = (255, 204, 204)
#softBlue = (173, 216, 230)
green = (50, 205, 50)
lavanda = (230, 230, 250)
pink = (255, 182, 193)
gray = (105, 105, 105)

#dis=pygame.display.set_mode((800,600))
#pygame.display.update()
dis_width = 800
dis_height = 600
dis=pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Милая змейка Маргариты 🌷🌸')

game_over=False #статус игры по дефолту ложь
x1 = dis_width/2 #cтартовое положение змейки по осям рассчитывается через переменные, указывающие размер игрового экрана
y1 = dis_height/2
snake_block=10 #укажем в переменной стандартную величину сдвига положения змейки при нажатии на клавиши
x1_change = 0
y1_change = 0

clock = pygame.time.Clock()
snake_speed=15 #скорость движения змейки.
font_style = pygame.font.SysFont(None, 50)

def message(msg,color):
   mesg = font_style.render(msg, True, color)
   dis.blit(mesg, [dis_width/2, dis_height/2])

while not game_over:
    # Обработка событий
    for event in pygame.event.get():
        #print(event) #выводить в терминал все произошедшие события
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN: #добавляем считывание направления движений с клавиатуры
            if event.key == pygame.K_LEFT:
                x1_change = -snake_block #шаг изменения положения змейки в пикселях
                y1_change = 0
            elif event.key == pygame.K_RIGHT:
                x1_change = snake_block
                y1_change = 0
            elif event.key == pygame.K_UP:
                y1_change = -snake_block
                x1_change = 0
            elif event.key == pygame.K_DOWN:
                y1_change = snake_block
                x1_change = 0

    if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0: #если координаты змейки выходят за рамки игрового поля, то игра должна закончиться
        game_over = True

    #движение змейки
    x1 += x1_change
    y1 += y1_change
    dis.fill(pink)

    #отрисовка змейки
    pygame.draw.rect(dis, green, [x1, y1, snake_block, snake_block])
    pygame.display.update()
    clock.tick(snake_speed)

message("Вы проиграли :(", gray)
pygame.display.update()
time.sleep(2)
pygame.quit()
quit()