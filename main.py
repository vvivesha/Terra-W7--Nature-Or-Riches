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

#test turtles:
x = turtle.Turtle()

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
#sq_two_x = sq_one + ((100 - 20) / 3)
#sq_two = (0, sq_two_x)
sq_two = (0, 0)
sq_three_x = p_max - 50
sq_three = (0, sq_three_x)

#mathy math math:
marginalized_w = width - 25
marginalized_h = height - 50

#sq_w = (marginalized_w - 100) / 5
#sq_h = (marginalized_h - 150) / 3
sq_w = (width - 85) / 3
sq_h = (height - 85) / 3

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

sq_status = "N/A"
sq_1_status = "N/A"
stat_sq1 = "*N/A selected"
selection_ready = False
sq_1 = "N/A"  #this is the finale
toggling = "N/A"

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
    screen.listen()
    screen.onkeyrelease(one, "space")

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

def confirm_select():
    global toggling
    global sq_1
    sq1.clear()
    sq_1 = toggling
    return  #***set next thing after "return"



def cancel_select():
    global toggling
    global sq_1
    sq1.clear()
    sq1.write("Canceled. \nYou are still toggling " + toggling + "\n Press --> on the selection page \nto select it.", align = "center", font = ("Verdana", 20, "italic"))
    return


def selection():
    global toggling  #to see what was selected
    global stat_sq1  #to update this value
    global sq_1_status  #to finish updating all related values (this one's value)
    sq1.clear()
    sq1.write("Preparing to select " + toggling + "; \npress the --> key to continue.\n Press the <-- key to cancel.", align = "center", font = ("Impact", 20, "underline"))
    screen.listen()
    screen.onkey(confirm_select, "Right")
    screen.listen()
    screen.onkey(cancel_select, "Left")

def none():
    global stat_sq1
    global toggling
    sq1.color("red", "red")
    sq1.write("N/A " + stat_sq1, align = "center", font = ("Imapct", 15, "bold"))
    toggling = "N/A"

def dig_site_select():
    global stat_sq1
    global toggling
    sq1.color("green", "white")
    sq1.write("DIG SITE " + stat_sq1, align = "center", font = ("Impact", 15, "bold"))
    toggling = "Dig Site"
    screen.ontimer(none, 1500)

def garden_select():
    global stat_sq1
    global toggling
    sq1.color("green", "white")
    sq1.write("GARDEN " + stat_sq1, align = "center", font = ("Impact", 15, "bold"))
    toggling = "Garden"
    screen.ontimer(dig_site_select, 1500)

def first():
    global sq_1_status
    if sq_1_status in ["N/A", "?Garden", "?Dig Site"]:
        sq1.clear()
        #sq1.color("gray", "gray")
        garden_select()
        #screen.ontimer(garden_select, 1500)


screen.listen()
screen.onkey()    #***is this even needed anymore; figure it out.

def one():
    global sq_1_status
    global selection_ready
    x.write("HIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII", align = "center", font = ("Impact", 20, "bold"))
    #if sq_1_status == "N/A":  #if sq_status is set as (unused):
    if selection_ready == False:  #this, outright bc you have to decide on squares in consecutive order. (ez-ier code hopefully)
        sq1.color("red", "red")
        sq1.stamp()
        screen.update()
        #screen.bgcolor("blue")
        #screen.update()
        sq1.pencolor("white")
        sq1.penup()
        sq1.goto(0, header_y - 100)
        sq1.write("Hold spacebar to \ntoggle Garden/Dig Site; \nrelease to select", align = "center", font = ("Verdana", 25, "underline"))
        sq1.color("red", "red")
        screen.update()
        if sq_1_status == "N/A":
            selection_ready = False
        if sq_1_status in ["?Garden", "?Dig Site"]:
            selection_ready = True
    t.clear()
    t.hideturtle()
    t1.hideturtle()
    t1.clear()
    screen.bgcolor("green")
    #screen.update()
    sq1.showturtle()
    sq2.showturtle()
    sq3.showturtle()

screen.listen()
screen.onkeypress(first, "space")

title_screen()
if sq_1_status in ["?Garden", "?Dig Site", "N/A"]:  #***make obtaining these values doable in the first place!!
    #***add what (function..?) to call upon right here

screen.listen()
screen.onkeyrelease(l_surprise, "l")


screen.mainloop()
turtle.done()