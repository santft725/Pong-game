from turtle import Turtle


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score1 = 0
        self.score2 = 0
        self.color("white")
        self.penup()
        self.hideturtle()

    def points(self):
        self.clear()
        self.goto(0, 260)
        self.write(f"SCORE",align="center", font=("Arial", 25, "normal"))
        self.goto(0, 220)
        self.write(f"{self.score1} | {self.score2}", align="center", font=("Arial", 25, "normal"))

    def user1(self):
        self.score1+=1
        self.points()

    def user2(self):
        self.score2+=1
        self.points()