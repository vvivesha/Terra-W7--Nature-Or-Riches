import turtle
import random
import time
#level and stages/levels
level = 0
l_zero = True
l_one = False
l_two = False
l_three = False
l_four = False

prize = "N/A"
boost_degree = 1 #1x/none!
skips = 0 #none
income = 0
income_changed = False

t = turtle.Turtle()
t1 = turtle.Turtle()

l = turtle.Turtle()
wall = turtle.Turtle()
q = turtle.Turtle()

sq1 = turtle.Turtle()
sq2 = turtle.Turtle()
sq3 = turtle.Turtle()
r1 = turtle.Turtle()
r2 = turtle.Turtle()
r3 = turtle.Turtle()

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Unclaimed Land - L" + str(level))
#screen.update()

screen.tracer(0)

#measurements!
width = screen.window_width()
height = screen.window_height()
u_max = height / 2
d_max = height / 2 * -1
p_max = width / 2
n_max = width / 2 * -1
header_y = u_max - 100
header = (0, header_y)
footer_y = d_max + 150  #tenative
footer = (0, footer_y)  #tenative bc footer_y is tenative :/
#footers being generously tiny so that the text-based terminal may have space at the bottom.
q_spot = (p_max - 25, header_y)

sq_one_x = n_max + 50
sq_one = (0, sq_one_x)

#mathy math math:
marginalized_w = width - 25
marginalized_h = height - 50

sq_w = (marginalized_w - 50) / 5
sq_h = (marginalized_h - 100) / 3

#anim config]
#shake_num = random.randint[2, 20]
#shake_deg = random.randint[-180, 180]

#turtle confi:
q.penup()
q.hideturtle()
q.goto(q_spot)
t1.penup()
wall.hideturtle()
l.hideturtle()
sq1.hideturtle()
sq2.hideturtle()
sq3.hideturtle()
r1.hideturtle()
r2.hideturtle()
r3.hideturtle()
sq1.penup()
sq2.penup()
sq3.penup()
r1.penup()
r2.penup()
r3.penup()
t1.hideturtle()
t.hideturtle()
t.color("white")
t1.color("yellow", "green")
t.penup()
sq1.hideturtle()

#squares/plots/land
sq1.shape("square")
sq2.shape("square")
sq3.shape("square")

#turtle sizes! (fixed sizes *hopefully*)
sq1.shape("square")
sq1.color("white", "white")  #so no overwriting, hopefully. Also to see the square because I can't see it rn.
#sq1.pencolor("white")
sq1.shapesize(stretch_wid = sq_w, stretch_len = sq_h, outline = 2)
sq1.goto(sq_one)

def fps():
    global income_changed
    global income
    if income_changed == True:
        q.clear()
        q.write("Income: $" + income)
    screen.update()
    screen.ontimer(fps, 16)

fps()

#function group 1:
def title_screen():  #l_zero
    screen.bgcolor("black")
    wall.clear()
    wall.hideturtle()
    l.clear()
    t1.hideturtle()
    t1.clear()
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
    t.goto(0, footer_y + 50)
    t1.goto(0, footer_y + 50)
    t1.shape("square")
    t1.shapesize(stretch_wid = 10, stretch_len = 20, outline = 1)
    t1.stamp()
    t1.hideturtle()
    t.showturtle()
    #screen.update()
    t.color("white", "white")
    t.pencolor("white")
    t.write("Feelin' lucky?", align = "center", font = ("Impact", 40, "underline"))
    t.hideturtle()
    t.setheading(0)
    t.right(90)
    t.forward(100)
    t.write("<Press L for a surprise>", align = "center", font = ("courier New", 15, "italic"))

def l_surprise():
    global prize
    global boost_degree
    global skips
    #global shake_deg
    #global shake_num
    t1.clear()
    wall.penup()
    wall.color("white", "white")
    wall.shape("square")
    wall.shapesize(stretch_wid = p_max, stretch_len = u_max, outline = 1)
    wall.setheading(0)
    wall.showturtle()
    lucky_list = ["income boost", "skip level"]
    prize = random.choice(lucky_list)
    t.clear()
    t1.clear()
    t1.hideturtle()
    l.hideturtle()
    #screen.update()
    l.penup()
    l.goto(0, 0)
    for shaking in range(8):
        wall.left(random.randint(-180, 180))
        wall.forward(random.randint(2, 20))
        #screen.update()
    if prize == "income boost":
        boost_deg = [1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2]
        boost_degree = random.choice(boost_deg)
        l.color("green")
        l.write("You won...\n" + str(boost_degree) + "x Income boost!!", align = "center", font = ("Courier New", 20, "bold"))
    if prize == "skip level":
        skips += 1
        l.color("green")
        l.write("You won...\n" + str(skips) + " skip!", align = "center", font = ("Courier New", 20, "bold"))
    screen.listen()
    screen.onkey(title_screen, "Return")


def one():
    t.clear()
    t.hideturtle()
    t1.hideturtle()
    t1.clear()
    screen.bgcolor("green")
    #screen.update()
    sq1.showturtle()
    sq2.showturtle()
    sq3.showturtle()

title_screen()

screen.listen()
screen.onkeyrelease(one, "space")
screen.listen()
screen.onkeyrelease(l_surprise, "l")


screen.mainloop()
turtle.done()