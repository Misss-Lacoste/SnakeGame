import unittest
import random

dis_width = 800
dis_height = 600
snake_block = 10


def check_wall_collision(x, y):
    """Проверка столкновения со стеной"""
    return x >= dis_width or x < 0 or y >= dis_height or y < 0


def check_self_collision(snake_Head, snake_List):
    """Проверка столкновения с собой"""
    for x in snake_List[:-1]:
        if x == snake_Head:
            return True
    return False


def generate_food():
    """Генерация еды"""
    foodx = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0
    return foodx, foody


class TestSnakeGame(unittest.TestCase):
    
    def test_start_position(self):
        """змейка начинается в центре"""
        x1 = dis_width / 2
        y1 = dis_height / 2
        self.assertEqual(x1, 400)
        self.assertEqual(y1, 300)
    
    def test_move_right(self):
        """движение вправо"""
        x1 = 400
        x1_change = snake_block
        x1 += x1_change
        self.assertEqual(x1, 410)
    
    def test_move_left(self):
        """движение влево"""
        x1 = 400
        x1_change = -snake_block
        x1 += x1_change
        self.assertEqual(x1, 390)
    
    def test_move_up(self):
        """движение вверх"""
        y1 = 300
        y1_change = -snake_block
        y1 += y1_change
        self.assertEqual(y1, 290)
    
    def test_move_down(self):
        """движение вниз"""
        y1 = 300
        y1_change = snake_block
        y1 += y1_change
        self.assertEqual(y1, 310)
    
    def test_wall_right(self):
        """столкновение с правой стеной"""
        self.assertTrue(check_wall_collision(800, 300))
    
    def test_wall_left(self):
        """столкновение с левой стеной"""
        self.assertTrue(check_wall_collision(-10, 300))
    
    def test_wall_top(self):
        """столкновение с верхней стеной"""
        self.assertTrue(check_wall_collision(400, -10))
    
    def test_wall_bottom(self):
        """столкновение с нижней стеной"""
        self.assertTrue(check_wall_collision(400, 600))
    
    def test_no_wall(self):
        """нет столкновения в центре"""
        self.assertFalse(check_wall_collision(400, 300))
    
    def test_self_collision_yes(self):
        """змейка врезалась в себя"""
        snake_Head = [400, 300]
        snake_List = [[400, 300], [390, 300], [380, 300]]
        self.assertTrue(check_self_collision(snake_Head, snake_List))
    
    def test_self_collision_no(self):
        """змейка не врезалась в себя"""
        snake_Head = [410, 300]
        snake_List = [[400, 300], [390, 300], [380, 300]]
        self.assertFalse(check_self_collision(snake_Head, snake_List))
    
    def test_food_in_screen(self):
        """еда в пределах экрана"""
        foodx, foody = generate_food()
        self.assertGreaterEqual(foodx, 0)
        self.assertLess(foodx, dis_width)
        self.assertGreaterEqual(foody, 0)
        self.assertLess(foody, dis_height)
    
    def test_food_on_grid(self):
        """еда на сетке (кратно 10)"""
        foodx, foody = generate_food()
        self.assertEqual(foodx % 10, 0)
        self.assertEqual(foody % 10, 0)
    
    def test_snake_grows(self):
        """змейка растет"""
        Length_of_snake = 1
        Length_of_snake += 1
        self.assertEqual(Length_of_snake, 2)
    
    def test_score_calculation(self):
        """расчет очков"""
        Length_of_snake = 5
        score = Length_of_snake - 1
        self.assertEqual(score, 4)
    
    def test_tail_removed(self):
        """хвост удаляется"""
        snake_List = [[400, 300], [390, 300]]
        Length_of_snake = 2
        snake_List.append([410, 300])
        if len(snake_List) > Length_of_snake:
            del snake_List[0]
        self.assertEqual(len(snake_List), 2)

if __name__ == '__main__':
    unittest.main()