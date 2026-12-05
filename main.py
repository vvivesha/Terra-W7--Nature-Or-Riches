import turtle
#level and stages/levels
level = 0
zero = True
one = False
two = False
three = False
four = False
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Unclaimed Land - L" + str(level))
t = turtle.Turtle()
sq1 = turtle.Turtle()
sq2 = turtle.Turtle()
sq3 = turtle.Turtle()
r1 = turtle.Turtle()
r2 = turtle.Turtle()
r3 = turtle.Turtle()

#turtle confi:
t.hideturtle()
t.penup()

#measurements!
width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = height / 2 * -1
p_max = width / 2
n_max = width / 2 * -1
header_y = u_max - 100
header = (0, header_y)

#mathy math math:
marginalized_w = width - 75
marginalized_h = height - 125

sq_w = (marginalized_w - 50) / 5
sq_h = (marginalized_h - 100) / 3

#turtle sizes! (fixed sizes *hopefully*)
sq1.shape("square")
sq1.color("gray")
sq1.pencolor("white")
sq1.shapesize(stretch_wid = sq_w, stretch_len = sq_h, outline = 2)


#function group 1:
def title_screen():  #zero
    screen.bgcolor("black")
    t.goto(header)
    t.pencolor("white")
    t.write("Dig for Treasure... \nor plant a Garden instead!", align = "center", font = ("Impact", 25, "bold"))
    t.setheading(0)
    t.right(90)
    t.forward(80)
    t.write("Treasure is rare but worth lots.", align = "center", font = ("Verdana", 20, "bold"))
    t.setheading(0)
    t.right(90)
    t.forward(90)
    t.write("Gardens ensure constant Income; \nUpgrade to keep it stabler.", align = "center", font = ("Verdana", 20, "bold"))
    t.setheading(0)
    t.right(90)
    t.forward(80)
    t.pencolor("green")
    t.write("<Press Space to exit this screen>", align = "center", font = ("Verdana", 18, "italic"))

def one():
    t.clear()
    screen.bgcolor("green")
    sq1.showturtle()
    sq2.showturtle()
    sq3.showturtle()

screen.listen()
screen.onkey(one, "space")

title_screen()

screen.mainloop()
turtle.done()