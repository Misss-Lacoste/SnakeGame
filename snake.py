import pygame
import time
import random #для еды

pygame.init()

pygame.mixer.init()
pygame.mixer.music.load('music.mp3')
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1) 

pink = (255, 204, 204)
magenta = (255,29,206)
green = (50, 205, 50)
lavanda = (127, 0, 255)
gray = (227,11,93)

#dis=pygame.display.set_mode((800,600))
#pygame.display.update()
dis_width = 800
dis_height = 600
dis=pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Margaret\'s snake🌸')
clock = pygame.time.Clock()
snake_block = 10 #укажем в переменной стандартную величину сдвига положения змейки при нажатии на клавиши
snake_speed=10 #скорость движения змейки
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def Your_score(score):
   value = score_font.render("Ваш счёт: " + str(score), True, magenta)
   dis.blit(value, [0, 0])

def our_snake(snake_block, snake_list):
   for x in snake_list:
       pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])

def message(msg, color):
   mesg = font_style.render(msg, True, color)
   dis.blit(mesg, [dis_width / 6, dis_height / 3]) #2, 3

def draw_tree(x, y):
   pygame.draw.polygon(dis, (34, 139, 34), [(x - 10, y + 80), (x + 50, y + 80), (x + 20, y + 50)])
   pygame.draw.polygon(dis, (34, 139, 34), [(x - 5, y + 60), (x + 45, y + 60), (x + 20, y + 30)])
   pygame.draw.polygon(dis, (34, 139, 34), [(x, y + 40), (x + 40, y + 40), (x + 20, y + 10)])
   pygame.draw.polygon(dis, (34, 139, 34), [(x + 5, y + 20), (x + 35, y + 20), (x + 20, y - 5)])
   pygame.draw.polygon(dis, (34, 139, 34), [(x + 10, y + 5), (x + 30, y + 5), (x + 20, y - 15)])
   
   star = (255, 215, 0)
   cx, cy = x + 20, y - 25 #центр звезды чуть выше верхушки
   star_points = [
       (cx, cy - 12), #верх
       (cx + 3, cy - 4), #внутренняя правая верхняя
       (cx + 12, cy - 4), #внешняя правая верхняя
       (cx + 5, cy + 2), 
       (cx + 8, cy + 11), 
       (cx, cy + 5),
       (cx - 8, cy + 11),
       (cx - 5, cy + 2), 
       (cx - 12, cy - 4), 
       (cx - 3, cy - 4),
   ]
   pygame.draw.polygon(dis, star, star_points)

def gameLoop(): #игровая логика в одной функции
   game_over = False #статус игры по дефолту ложь
   game_close = False
   x1 = dis_width/2 #cтартовое положение змейки по осям рассчитывается через переменные, указывающие размер игрового экрана
   y1 = dis_height/2 
   x1_change = 0
   y1_change = 0
   snake_List = [] #Создаём список, в котором будем хранить показатель текущей длины змейки.
   Length_of_snake = 1
   foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0 
#Создаём переменную, которая будет указывать расположение еды по оси х.
   foody = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0 
#Создаём переменную, которая будет указывать расположение еды по оси y.
   while not game_over:
       while game_close == True:
           dis.fill(pink)
           message("Вы проиграли :( но в следующий раз повезет! Q - выйти, C - новая игра!", gray)
           Your_score(Length_of_snake - 1)

           tree_x = dis_width - 100
           tree_y = dis_height - 120
           draw_tree(tree_x, tree_y)
           
           pygame.display.update()
           for event in pygame.event.get():
               #print(event) #выводить в терминал все произошедшие события
               if event.type == pygame.KEYDOWN: #добавляем считывание направления движений с клавиатуры
                   if event.key == pygame.K_q:
                       game_over = True
                       game_close = False
                   if event.key == pygame.K_c:
                       gameLoop()
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               game_over = True
           if event.type == pygame.KEYDOWN:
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
           game_close = True

       x1 += x1_change #движение змейки
       y1 += y1_change
       dis.fill(pink)
       pygame.draw.rect(dis, lavanda, [foodx, foody, snake_block, snake_block])
       snake_Head = [] #список, в котором будет храниться  показатель длины змейки при движениях
       snake_Head.append(x1) #добавляем значения в список при изменении по оси х
       snake_Head.append(y1) #добавляем значения в список при изменении по оси y
       snake_List.append(snake_Head)
       if len(snake_List) > Length_of_snake:
           del snake_List[0] #удаляем первый элемент в списке длины змейки, чтобы она не увеличивалась сама по себе при движениях
       for x in snake_List[:-1]: #проверяем кроме головы(если не врезалась в себя)
           if x == snake_Head:
               game_close = True
       our_snake(snake_block, snake_List)
       pygame.display.update()
       if x1 == foodx and y1 == foody: #указываем, что в случаях, если координаты головы змейки совпадают с координатами еды, еда появляется в новом месте, а длина змейки увеличивается на одну клетку
           foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
           foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
           Length_of_snake += 1
       clock.tick(snake_speed)
   pygame.quit()
   quit()
gameLoop()