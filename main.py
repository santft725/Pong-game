from turtle import Screen
from paddle import Paddle
from scoreboard import Score
from ball import Ball
import time

screen = Screen()
screen.title("Pong")
screen.setup(800,600)
screen.bgcolor("black")
screen.tracer(0)

user1 = Paddle((-360,0))
user2 = Paddle((360,0))
score = Score()
ball = Ball()

screen.listen()
screen.onkey(user1.up , "w")
screen.onkey(user1.down ,"s")
screen.onkey(user2.up , "i")
screen.onkey(user2.down,"k")


score.points()

game_is_on = True

while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if (ball.distance(user2) < 40 and ball.xcor() > 340) or \
        (ball.distance(user1) < 40 and ball.xcor() < -340):
        ball.bounce_x()

    if ball.xcor() > 420:
        score.user1()
        ball.reset()

    if ball.xcor() < -420:
        score.user2()
        ball.reset()

screen.exitonclick()