from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 80, "normal")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score_left = 0
        self.score_right = 0
        self.penup()
        self.hideturtle()
        self.speed("fastest")
        self.goto(0, 200)
        self.color("white")
        self.write_score()

    def write_score(self):
        self.clear()
        self.write(f"{self.score_left} : {self.score_right}", align=ALIGNMENT, font=FONT)

    def increase_left_score(self):
        self.score_left += 1
        self.write_score()

    def increase_right_score(self):
        self.score_right += 1
        self.write_score()