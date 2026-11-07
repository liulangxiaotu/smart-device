import turtle

turtle.color("black", "green")
turtle.setheading(270)
turtle.begin_fill()
turtle.circle(100, 180)
turtle.goto(0, 0)
turtle.end_fill()

turtle.penup()
turtle.goto(10, 0)
turtle.setheading(270)
turtle.pendown()
turtle.color("black", "red")
turtle.begin_fill()
turtle.circle(90, 180)
turtle.goto(10, 0)
turtle.end_fill()

# class i:
#     ...

turtle.hideturtle()
turtle.done()
