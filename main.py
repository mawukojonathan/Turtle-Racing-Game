import random
from turtle import Turtle, Screen
t = Turtle()
t.hideturtle()
screen = Screen()

screen.screensize(canvwidth=400, canvheight=300)
user_input = screen.textinput(title='Turtle Race', prompt='Which turtle is going to win the race? Enter a colour: ')

red_turtle = Turtle()
red_turtle.penup()
red_turtle.color('red')
red_turtle.shape('turtle')

red_turtle.setpos(x=-350, y=-30)

orange_turtle = Turtle()
orange_turtle.penup()
orange_turtle.color('orange')
orange_turtle.shape('turtle')

orange_turtle.setpos(x=-350,y=0)

yellow_turtle = Turtle()
yellow_turtle.penup()
yellow_turtle.color('yellow')
yellow_turtle.shape('turtle')

yellow_turtle.setpos(x=-350,y=30)

green_turtle = Turtle()
green_turtle.penup()
green_turtle.color('green')
green_turtle.shape('turtle')

green_turtle.setpos(x=-350,y=60)

blue_turtle = Turtle()
blue_turtle.penup()
blue_turtle.color('blue')
blue_turtle.shape('turtle')

blue_turtle.setpos(x=-350,y=90)

purple_turtle = Turtle()
purple_turtle.penup()
purple_turtle.color('purple')
purple_turtle.shape('turtle')

purple_turtle.setpos(x=-350,y=120)

list_of_turtles = [red_turtle,orange_turtle,yellow_turtle,green_turtle,blue_turtle,purple_turtle]

first = ""
flag = False
def finish_line():
    global first,flag
    for i in list_of_turtles:
        if i.xcor() == 340:
            first = i.color()[0]
            screen.bye()
            flag = True

while flag != True:
    random.choice(list_of_turtles).speed(random.randint(0,11))
    random.choice(list_of_turtles).fd(5)
    finish_line()

if user_input == first:
    print(f"you win {first} came first")
else:
    print(f"you loose {first} came first")

