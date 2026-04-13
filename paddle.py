from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(1,5)
        self.speed("fastest")
        self.setheading(90)
        self.penup()
        self.goto(position)


    def up(self):
        if self.ycor() < 200:
            self.forward(20)

    def down(self):
        if self.ycor() > -200:
            self.backward(20)