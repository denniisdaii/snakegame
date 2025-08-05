from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("snake")
screen.tracer(0)
play = True

snake = Snake()
food = Food()
scoreboard = Scoreboard()
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

screen.update()
while play:
    screen.update()
    time.sleep(0.1)
    snake.move()
    
    # Detecting collision with food
    if snake.head.distance(food) < 15:
        scoreboard.increase_score()
        food.respawn()
        snake.extend()
        
    # Detect collision with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        scoreboard.reset_board()
        snake.clear()
        snake.reset()
    # Detect collsion with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset_board()
            snake.reset()


    
screen.exitonclick()