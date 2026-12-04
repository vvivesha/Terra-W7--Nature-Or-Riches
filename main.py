import turtle
screen = turtle.Screen()
screen.bgcolor("green")
screen.title("Unclaimed Land - S" + )
t = turtle.Turtle()
sq1 = turtle.Turtle()
sq2 = turtle.Turtle()
sq3 = turtle.Turtle()
r1 = turtle.Turtle()
r2 = turtle.Turtle()
r3 = turtle.Turtle()

#measurements!
width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = height / 2 * -1
p_max = width / 2
n_max = width / 2 * -1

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
def title_screen():
    t.write()