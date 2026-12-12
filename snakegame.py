#libaries
import turtle
import time
import random
import winsound

d = 0.1 #delay

#score
score = 0
high_score = 0 

sound_on = True

paused = False

#screen
wn = turtle.Screen()
wn.title("Snake Game by Avantika")
wn.bgcolor("#FFF4BD")
wn.setup(width=700, height=700)
wn.tracer(0)

#coin
wn.register_shape("coin.gif")

#border
border = turtle.Turtle()
border.speed(0)
border.color("white")
border.penup()
border.pensize(30)
border.hideturtle()

border.goto(-340, -334) #CHANGE IF NEEDED
border.pendown()

for _ in range(4):
    for i in range(27):
        if i % 2 == 0:
            border.color("#FCE98A")
        else:
            border.color("#3F9038")
        border.forward(674/27)
    border.left(90)

border.penup()

border.goto(-340, 260)
border.pendown()
border.forward(674)
border.penup()

#head of snake
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#398932")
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

pause_button = turtle.Turtle()
pause_button.speed(0)
pause_button.penup()
pause_button.hideturtle()
pause_button.goto(-250, 275)

#pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 281)
pen.write("Score: 0   High Score: 0", align = "center", font =("Courier", 24, "normal"))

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

def toggle_sound():
    global sound_on
    sound_on = not sound_on

def toggle_pause(x, y):
    global paused
    if -285 <= x <= -215 and 250 <= y <= 300:
        paused = not paused
        draw_pause_button()

def draw_pause_button():
    pause_button.clear()
    pause_button.goto(-250, 275)

    if paused:
        pause_button.write("▶", align="center", font=("Arial",24,"bold"))
    else:
        pause_button.write("Ⅱ", align="center", font=("Arial", 24, "bold"))



#connect keyboard to func
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
wn.onkeypress(toggle_sound, "m")

wn.onclick(toggle_pause)
draw_pause_button()

#what makes game to loop
while True: 
    wn.update()

    if paused: 
        time.sleep(0.05)
        continue
    #collision with border?
    if head.xcor()>300 or head.xcor() < -300 or head.ycor()>220 or head.ycor()<-300:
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
        pen.write("Score: {}   High Score: {}".format(score, high_score), align = "center", font = ("Courier", 24, "normal"))
    
    #colision with coin?
    if head.distance(food) < 20: # move food to random
        if sound_on:
            winsound.PlaySound("coinsound.wav", winsound.SND_FILENAME | winsound.SND_ASYNC) 
        x =  random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x,y)
            
        #add segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("#61CC57")
        new_segment.penup()
        segments.append(new_segment)

        #shorten delay
        d -= 0.001
        
        #score inc
        score += 1
        
        if score > high_score:
            high_score = score

        pen.clear()
        pen.write("Score: {}   High Score: {}".format(score, high_score), align = "center", font = ("Courier", 24, "normal"))
        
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
            pen.write("Score: {} High Score: {}".format(score, high_score), align = "center", font = ("Courier", 24, "normal"))

    time.sleep(d)

wn.mainloop() #don't know why not available, will try fixing later
 