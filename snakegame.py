#libaries
import turtle
import time
import random
import winsound

d = 0.1 #delay

#score
score = 0
high_score = 0 

#screen
wn = turtle.Screen()
wn.title("Snake Game by Avantika")
wn.bgcolor("purple")
wn.setup(width=700, height=700)
wn.tracer(0)

#coin
wn.register_shape("coin.gif")

#border
border = turtle.Turtle()
border.speed(0)
border.color("white")
border.penup()
border.pensize(25)
border.hideturtle()
border.goto(-340, -334) #CHANGE IF NEEDED
border.pendown()

for _ in range(4):
    border.forward(674)
    border.left(90)

border.penup()

#head of snake
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)
head.direction = "stop"

#food
food = turtle.Turtle()
food.speed(0)
food.shape("coin.gif")
food.penup()
food.goto(0,100)

segments = []

#pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")  #CSS will be done later!!!
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0   High Score: 0", align = "center", font =("times new roman", 24, "normal"))

#funcs
def go_up():
    if head.direction != "down": #making sure don't run into own body
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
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
    if head.xcor()>320 or head.xcor() < -320 or head.ycor()>320 or head.ycor()<-320:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        for segment in segments: #hide segments
            segment.goto(1000, 1000) 
            
        #clear
        segments.clear()

        #score reset
        score = 0

        #reset delay
        d = 0.1
        
        pen.clear()
        pen.write("Score: {}   High Score: {}".format(score, high_score), align = "center", font = ("times new roman", 24, "normal"))
    
    #colision with coin?
    if head.distance(food) < 20: # move food to random
        winsound.PlaySound("coinsound.wav", winsound.SND_FILENAME | winsound.SND_ASYNC) 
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

        #shorten delay
        d -= 0.001
        
        #score inc
        score += 1
        
        if score > high_score:
            high_score = score

        pen.clear()
        pen.write("Score: {}   High Score: {}".format(score, high_score), align = "center", font = ("times new roman", 24, "normal"))
        
    #reverse order of segments
    for index in range(len(segments)-1, 0, -1):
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

            score = 0

            #reset delay
            d = 0.1

            pen.clear()
            pen.write("Score: {} High Score: {}".format(score, high_score), align = "center", font = ("times new roman", 24, "normal"))

    time.sleep(d)

wn.mainloop() #don't know why not available, will try fixing later
 