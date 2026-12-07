import turtle
import random
import time
#level and stages/levels
fps_times = 0
level_changed = False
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
earnings_active = False
earnings = income * boost_degree
money_time = False
level_fragments = 0
progress = -1  #anything but what's in range and can trigger added levels accidentally/unintentionally.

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
d_max = (height / 2) * -1
p_max = width / 2
n_max = (width / 2) * -1
header_y = u_max - 100
header = (0, header_y)
footer_y = d_max + 150  #tenative
footer = (0, footer_y)  #tenative bc footer_y is tenative :/
#footers being generously tiny so that the text-based terminal may have space at the bottom.
#q_spot = (p_max - 25, header_y)
q_spot = (header)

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
#sq1.shapesize(stretch_wid = sq_w, stretch_len = sq_h, outline = 2)
sq1.shapesize(stretch_wid = 10, stretch_len = 35, outline = 2)
#sq1.goto(sq_one)
sq1.goto(0, -200)

sq_status = "N/A"
sq_1_status = "N/A"
stat_sq1 = "*N/A selected"
selection_ready = False
sq_1 = "N/A"  #this is the finale
toggling = "N/A"

success = False


r_key_pressed = False  
arrow_pressed = False
# space = "not pressed"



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
    t.forward(50)
    t.write("Treasure is rare but worth lots.", align = "center", font = ("Verdana", 20, "bold"))
    t.setheading(0)
    t.right(90)
    t.forward(75)
    t.write("Gardens ensure constant Income; \nUpgrade to keep it stabler.", align = "center", font = ("Verdana", 20, "bold"))
    t.setheading(0)
    t.right(90)
    t.forward(40)
    t.pencolor("green")
    t.write("<Press '.' to exit this screen>", align = "center", font = ("Verdana", 18, "italic"))
    screen.update()
    t.goto(0, footer_y + 50)
    t1.goto(0, footer_y + 50)
    #t1.goto(0, footer_y + 50)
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
    t.write("<Press L for a surprise>", align = "center", font = ("Courier New", 15, "italic"))
    screen.update()
    #screen.listen()
    #screen.onkey(one, "1")
    #screen.ontimer(title_screen, 5000)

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
    wall.shapesize(stretch_wid = 100, stretch_len = 100, outline = 1)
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
        l.write("You won...\n" + str(boost_degree) + "x Income boost!!\n Press Enter to go back", align = "center", font = ("Courier New", 20, "bold"))
    if prize == "skip level":
        skips += 1
        l.color("green")
        l.write("You won...\n" + str(skips) + " skip!\n Press Enter to go back", align = "center", font = ("Courier New", 20, "bold"))
    screen.listen()
    screen.onkey(title_screen, "Return")

def confirm_select():
    global toggling
    global sq_1
    global selection_ready
    global sq_1_status
    global earnings_active
    sq1.clear()
    selection_ready = True
    sq_1 = toggling
    sq_1_status = toggling
    stat_sq1 = toggling
    sq1.color("green", "green")
    sq1.stamp()
    sq1.color("white", "white")
    sq1.write("Success!", align = "center", font = ("Courier New", 20, "bold"))
    earnings_active = True
    #return  #***set next thing after "return"
    main_screen()
    #return



def cancel_select():
    global toggling
    global sq_1
    global selection_ready
    global stat_sq1
    global success
   # if success == True:
        #ima commit bc i forgot to and bc i never rly got muc progress and was always lost ever since using "returns" and trying to get to main_screen(). I'll continue this code soona fter committing.

    #if selection_ready == False:
        ##return
        #first()
    sq1.clear()
    t.clear()
    t1.clear()
    stat_sq1 = "N/A"
    selection_ready = False
    sq1.write("Canceled. \nYou are still toggling " + toggling + "\n Press . to go back", align = "center", font = ("Verdana", 20, "italic"))
    #return  #***do i commnent this out or undo that..?


def selection():
    global arrow_pressed
    global toggling  #to see what was selected
    global stat_sq1  #to update this value
    global sq_1_status  #to finish updating all related values (this one's value)
    global selection_ready
    global success
    if success == True:
        main_screen()
    #if selection_ready == False:
        ##return
        #first()
    sq1.clear()
    t.clear()
    t1.clear()
    arrow_pressed = True
    sq1.write("Preparing to select " + toggling + "; \npress + to continue.\n Press - to cancel.", align = "center", font = ("Impact", 20, "underline"))
    screen.listen()
    screen.onkey(confirm_select, "plus")
    screen.listen()
    screen.onkey(cancel_select, "minus")

def none():
    global stat_sq1
    global toggling
    #global space
    global selection_ready
    global success
    if success == True:
        main_screen()
    #if selection_ready == False:
        ##return
        #first()
    #space = "held"
    sq1.clear()
    sq1.color("red", "red")
    #sq1.color("red", "red")
   # sq1.color("black", "black")
    sq1.stamp()
    sq1.color("white", "white")
    sq1.write("N/A " + stat_sq1, align = "center", font = ("Imapct", 15, "bold"))
    screen.update()
    toggling = "N/A"
    screen.listen()
    #screen.onkeyrelease(first, "space")
    screen.ontimer(first, 3000)

def dig_site_select():
    global stat_sq1
    global toggling
    #global space
    global selection_ready
    global success
    if success == True:
        main_screen()
    #if selection_ready == False:
        ##return
        #first()
    #space = "held"
    sq1.clear()
   # sq1.color("green", "white")
    sq1.color("blue", "blue")
    sq1.stamp()
    sq1.color("white", "white")
    sq1.write("DIG SITE " + stat_sq1, align = "center", font = ("Impact", 15, "bold"))
    screen.update()
    toggling = "Dig Site"
    screen.listen()
    screen.onkey(selection, "Right")
    screen.listen()
    screen.onkey(selection, "Left")
    screen.listen()
    #screen.onkeyrelease(none, "space")
    screen.ontimer(none, 3000)

def garden_select():
    global stat_sq1
    global toggling
    #global space
    global selection_ready
    global success
    if success == True:
        main_screen()
    #if selection_ready == False:
        ##return
        #first()
    #space = "held"
    sq1.clear()
    sq1.hideturtle()
   # sq1.color("green", "white")
    sq1.color("blue", "blue")
    sq1.stamp()
    sq1.color("white", "white")
    sq1.write("GARDEN " + stat_sq1, align = "center", font = ("Impact", 15, "bold"))
    screen.update()
    toggling = "Garden"
    screen.listen()
    screen.onkey(selection, "Right")
    screen.listen()
    screen.onkey(selection, "Left")
    screen.listen()
    #screen.onkeyrelease(dig_site_select, "space")
    screen.ontimer(dig_site_select, 3000)

def first():
    global sq_1_status
    global sq_1
    global selection_ready
    #global space
    #if selection_ready == False:
        #return
    #space = "pressed"
    if sq_1 in ["Garden", "Dig Site"]:
        sq1.clear()
        t.clear()
        t1.clear()
        sq1.color("green", "green")
        sq1.stamp()
        sq1.pencolor("blue")
        sq1.write("Success!!", align = "center", font = ("Courier New", 30, "normal"))
        screen.update()
        selection_ready = True
        main_screen()
    if sq_1_status in ["N/A", "?Garden", "?Dig Site"]:
        sq1.clear()
        x.penup()
        x.goto(0, 0)
       # x.write("Choose an option.", align = "center", font = ("Impact", 30, "normal"))
        screen.update()
        #sq1.color("gray", "gray")
        garden_select()
        #screen.ontimer(garden_select, 1500)


#screen.listen()
#screen.onkey()    #***is this even needed anymore; figure it out.

def one():
    global sq_1_status
    global selection_ready
    x.write("HIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII", align = "center", font = ("Impact", 20, "bold"))
    #if sq_1_status == "N/A":  #if sq_status is set as (unused):
    if selection_ready == True:
        sq1.clear()
        if sq_1 == "Garden":
            sq1.color("green", "green")
            screen.update()
        if sq_1 == "Dig Site":
            sq1.color("brown", "brown")  #***add continuation from this
            screen.update()
    if selection_ready == False:  #this, outright bc you have to decide on squares in consecutive order. (ez-ier code hopefully)
        #sq1.color("red", "red")
        screen.bgcolor("blue")
        sq1.stamp()
        screen.update()
        #screen.bgcolor("blue")
        #screen.update()
        ##sq1.pencolor("white")
        sq1.penup()
        sq1.goto(0, 0)
        sq1.color("red", "red")
        sq1.stamp()
        sq1.color("white", "white")
        #sq1.goto(0, header_y - 100)
        sq1.write("Hold spacebar to \ntoggle Garden/Dig Site; \nrelease to select", align = "center", font = ("Verdana", 25, "underline"))
        sq1.color("red", "red")
        screen.update()
        if sq_1_status == "N/A":
            selection_ready = False
            screen.listen()
            screen.onkey(first, "space")  #*** fulfill the promised instructions writitng above abt holding spacebar.
            #first()
        if sq_1_status in ["?Garden", "?Dig Site"]:
            selection_ready = True
    t.clear()
    t.hideturtle()
    t1.hideturtle()
    t1.clear()
    screen.bgcolor("green")
    ##screen.update()
    #sq1.showturtle()
    #sq2.showturtle()
    #sq3.showturtle()

screen.listen()
screen.onkey(first, "period")
screen.listen()
screen.onkey(l_surprise, "l")

def work():
    global level
    global level_fragments
    global progress
    global level_changed
    progress = random.randint(0, 100)
    if progress == 0:
        level += 1
        level_changed = True
    elif progress >= 90:
        level += 1
        level_changed = True
    elif progress > 50:
        level_fragments += 1
        if level_fragments == 2:
            level += 1
            level_changed = True
    elif progress < 50:
        level_fragments += 1
        if level_fragments == 5:
            level += 1
            level_changed = True

def super_work():
    global level
    global level_fragments
    global level_changed
    global progress
    progress = random.randint(40, 110)
    if progress == 0:
        level += 1
        level_changed = True
    elif progress >= 90:
        level += 1
        level_changed = True
    elif progress > 50:
        level_fragments += 1
        if level_fragments == 2:
            level += 1
            level_changed = True
    elif progress < 50:
        level_fragments += 1
        if level_fragments == 5:
            level += 1
            level_changed = True

def dig():
    global level
    global level_fragments
    global progress
    global level_changed
    progress = random.randint(0, 100)
    if progress == 0:
        level += 1
        level_changed = True
    elif progress >= 90:
        level += 1
        level_changed = True
    elif progress > 50:
        level_fragments += 1
        if level_fragments == 2:
            level += 1
            level_changed = True
    elif progress < 50:
        level_fragments += 1
        if level_fragments == 5:
            level += 1
            level_changed = True

def super_dig():
    global level
    global level_fragments
    global level_changed
    global progress
    progress = random.randint(40, 110)
    if progress == 0:
        level += 1
        level_changed = True
    elif progress >= 90:
        level += 1
        level_changed = True
    elif progress > 50:
        level_fragments += 1
        if level_fragments == 2:
            level += 1
            level_changed = True
    elif progress < 50:
        level_fragments += 1
        if level_fragments == 5:
            level += 1
            level_changed = True



#def fps():
 #   global income_changed
  #  global income
   # global earnings_active
   # global boost_degree
   # #if earnings_active == True:
  #  if income_changed == True:
    #    q.clear()
   #     q.write("Income: $" + income * boost_degree)
  #  screen.update()
    #screen.ontimer(fps, 16)

#fps()

def fps():
    global income_changed
    global income
    global earnings_active
    global boost_degree
    global sq_1_status
    global level
    global level_changed
    global fps_times
    #if earnings_active == True:
    if level_changed == True:
        x.clear()
        x.color("white", "white")
        x.write("See this window's title \nto view your current level!\nNext upgrade costs $15\nYour Income is: $" + str(income * boost_degree) + "\nYour level is: " + str(level), align = "center", font = ("Courier New", 15, "italic"))
        screen.update()
        level_changed = False
    fps_times += 1
    if fps_times == 16:
        level += 1
        screen.title(sq_1_status + " - L" + level)
    if income_changed == True:
        q.clear()
        #q.write("Income: $" + str(income * boost_degree))
        q.write("Income: $" + str(earnings))
        income_changed = False
    screen.update()
    #screen.ontimer(fps, 16)

fps()

def dig_site_money():
    global income
    global income_changed
    global earnings
    global level
    global money_time
    money_time = True
    if level == 0:
        income = 0
    if level == 1:
        income = 3
    if level == 2:
        income = 5
    if level == 3:
        income = 8
    if level == 4:
        income = 10
    if level == 5:
        income = 15
    if level == 6:
        income = 20
    if level == 7:
        income = 28
    if level == 8:
        income = 45
    if level == 9:
        income = 62
    if level == 10:
        income = 85
    if level >= 10:
        income = 102
    screen.ontimer(dig_site_money, 1600)


def garden_money():
    global income
    global income_changed
    global earnings
    global level
    global money_time
    money_time = True
    if level == 0:
        income = 0
    if level == 1:
        income = 3
    if level == 2:
        income = 5
    if level == 3:
        income = 8
    if level == 4:
        income = 10
    if level == 5:
        income = 15
    if level == 6:
        income = 20
    if level == 7:
        income = 28
    if level == 8:
        income = 45
    if level == 9:
        income = 62
    if level == 10:
        income = 85
    if level >= 10:
        income = 102
    screen.ontimer(garden_money, 1600)


title_screen()

def main_screen():
    global sq_1_status
    global income
    global income_changed
    global earnings_active
    global income
    global boost_degree
    #screen.clear()
    #sq1.clear()
    sq1.clear()
    sq1.hideturtle()
    if sq_1_status == "Garden":
        sq1.color("brown", "brown")
        #sq1.showturtle()
        sq1.stamp()
        screen.update()
        #sq1.pencolor("white")
        x.penup()
        x.hideturtle()
        x.goto(0, 0)
        x.color("white", "white")
        x.write("See this window's title \nto view your current level!\nNext upgrade costs $15\nYour Income is: $" + str(income * boost_degree) + "\nYour level is: " + str(level), align = "center", font = ("Courier New", 15, "italic"))
        screen.update()
        garden_money()
    if sq_1_status == "Dig Site":
        sq1.color("brown", "brown")
        #sq1.showturtle()
        sq1.stamp()
        screen.update()
        #sq1.pencolor("white")
        x.hideturtle()
        x.penup()
        x.color("white", "white")
        x.goto(0, 0)
        x.write("See this window's title \nto view your current level!\nNext upgrade costs $15\nYour Income is: $" + str(income * boost_degree) + "\nYour level is: " + str(level), align = "center", font = ("Courier New", 15, "italic"))
        dig_site_money()
        screen.update()
    sq1.shapesize(stretch_wid = 20, stretch_len = 20, outline = 1)
    screen.bgcolor("blue")
    screen.update()
    sq1.showturtle()
    if sq_1_status == "Garden":
        sq1.color("green", "green")
        earnings_active = True
    if sq_1_status == "Dig Site":
        sq1.color("brown", "brown")
        earnings_active = True
    #else:
        #sq1.color("pink", "pink")
    screen.update()


###sq_1_status
###income
###income_changed
###earnings_active

# #screen.clear()
# #sq1.clear()
# screen.bgcolor("blue")
# screen.update()
# sq1.showturtle()
# if sq_1_status == "Garden":
#     sq1.color("green", "green")
#     earnings_active = True
# if sq_1_status == "Dig Site":
#     sq1.color("brown", "brown")
#     earnings_active = True
# #else:
#     #sq1.color("pink", "pink")
# screen.update()

# screen.clear()
# sq1.goto(n_max + 100, 0)

#def main_screen():
 #   global sq_1_status
 #   global income
 #   global income_changed
  #  global earnings_active
  #  #screen.clear()
 #   sq1.clear()
 #   screen.bgcolor("blue")
 #   screen.update()
 #   sq1.showturtle()
  #  if sq_1_status == "Garden":
 #       sq1.color("green", "green")
 #       earnings_active = True
 #   if sq_1_status == "Dig Site":
 #       sq1.color("brown", "brown")
 #       earnings_active = True
 #   #else:
  #      #sq1.color("pink", "pink")
 #   screen.update()


# def useless_temp_function():
#     x.penup()
#     x.goto(footer)
#     x.write("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAa")

#title_screen()
#if sq_1_status in ["?Garden", "?Dig Site", "N/A"]:  #***make obtaining these values doable in the first place!!
   # #***add what (function..?) to call upon right here
   # useless_temp_function()
#if sq_1_status in ["Garden", "Dig Site"] and stat_sq1 in ["Garden", "Dig Site"] and sq_1_status in ["Garden", "Dig Site"]:
  #  main_screen()
#else:
 #   selection_ready = False
  #  one()

#screen.clear()
# def two():
#     screen.bgcolor("pink")

#main_screen()
#two()

screen.listen()
screen.onkey(dig, "d")
screen.listen()
screen.onkey(super_dig, "D")

# if money_time == True:
#     screen.listen()
#     screen.onkey(work, "w")
#     screen.listen()
#     screen.onkey(super_work, "W") #secrettt!

screen.listen()
screen.onkey(work, "w")
screen.listen()
screen.onkey(super_work, "W") #secrettt!

screen.mainloop()
turtle.done()