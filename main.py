from turtle import Screen
from score import Scoreboard
from middle import Middle
from paddle import Paddle
from ball import Ball
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
screen.listen()
screen.onkey(r_paddle.move_up, "Up")
screen.onkey(r_paddle.move_down, "Down")
screen.onkey(l_paddle.move_up, "w")
screen.onkey(l_paddle.move_down, "s")
screen.onkey(l_paddle.move_up, "W")
screen.onkey(l_paddle.move_down, "S")

ball = Ball()

scoreboard = Scoreboard()
scoreboard.write_score()
middle = Middle()

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if ball.ycor() > 280  or ball.ycor() < -280:
        ball.bounce_y()

    if ball.xcor() > 320 and ball.distance(r_paddle) < 50:
        ball.bounce_x()
    elif ball.xcor() > 380:
        scoreboard.increase_left_score()
        ball.start_again()

    if ball.xcor() < -320 and ball.distance(l_paddle) < 50:
        ball.bounce_x()
    elif ball.xcor() < -380:
        scoreboard.increase_right_score()
        ball.start_again()





screen.exitonclick()