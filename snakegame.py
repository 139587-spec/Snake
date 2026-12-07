#libaries
import turtle
import time
import random

d = 0.1 #delay

#screen
wn = turtle.Screen()
wn.title("Snake Game by Avantika")
wn.bgcolor("purple")
wn.setup(width=700, height=700)
wn.tracer(0)

#head of snake
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.goto(0,0)
head.penup()
head.direction = "stop"

#food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("yellow")
food.penup()
food.goto(0,100)

segments = []

#funcs
def go_up():
    head.direction = "up"

def go_down():
    head.direction = "down"

def go_left():
    head.direction = "left"

def go_right():
    head.direction = "right"


def move(): #movement
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    
    if head.direction == "down":
        y= head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x -20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

#connect keyboard to func
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

#what makes game to loop
while True: 
    wn.update()

    
    #collision with border?
    if head.xcor()>290 or head.xcor() < -290 or head.ycor()>290 or head.ycor()<290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        for segment in segments: #hide segments
            segment.goto(1000,1000) 
            
        #clear
        segments.clear()
    
    #colision with food?
    if head.distance(food) < 20: # move food to random
        x =  random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x,y)
            
        #add segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("dark gray")
        new_segment.penup()
        segments.append(new_segment)
        
    #reverse order of segments
    for index in range(len(segments)-1, 0,-1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x,y)

    #0 segment
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)
    
    move()
    #head collisions
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"

            #hide segment
            for segment in segments:
                segment.goto(1000, 1000)

            #clear
            segments.clear()

    time.sleep(d)

wn.mainloop() #don't know why not available, will try fixing later
 