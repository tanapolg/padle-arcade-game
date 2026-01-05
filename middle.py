from turtle import Turtle

class Middle(Turtle):

    def __init__(self):
        super().__init__()
        self.draw_middle()

    def draw_middle(self):
        self.hideturtle()
        self.color("white")
        self.speed("fastest")
        self.penup()
        self.goto(0, 300)
        self.setheading(270)

        while self.ycor() >= -300:
            self.pendown()
            self.forward(20)
            self.penup()
            self.forward(20)
