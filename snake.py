import turtle
import random
import time

delay=0.1
sc=0
hc=0
bodies=[]
#creating a screen
s=turtle.Screen()
s.title("Snamke Game ")
s.bgcolor("Black")
s.setup(width=600,height=600)
# creating a head
head=turtle.Turtle()
head.speed(0)
head.shape("circle")
head.color("blue")
head.fillcolor("white")
head.penup()
head.goto(0,0)
head.direction="stop"
# creating a food for snake
food=turtle.Turtle()
food.speed(0)
food.shape("square")
food.color("white")
food.fillcolor("blue")
food.penup()
food.ht()  #for hiding a turtle
food.goto(190,220)
food.st()   #for showing a turtle
#creating a score board
sb=turtle.Turtle()
sb.penup()
sb.ht()
sb.goto(-280,280)
sb.color("red")
sb.write("Score:()   |   Hight score:()")#to print a score on the creen
#creating function for moving in all direction
def MoveUp():
    if(head.direction!='down'):
        head.direction='up'
def MoveDown():
    if(head.direction!='up'):
        head.direction='down'
def MoveLeft():
    if(head.direction!='right'):
        head.direction='left'
def MoveRight():
    if(head.direction!='left'):
        head.direction='right'
def MoveStop():
        head.direction='stop'

def Move():
    if(head.direction=='up'):
        y=head.ycor()
        head.sety(y+20)
    if(head.direction=='left'):
        x=head.xcor()
        head.setx(x-20)
    if(head.direction=='down'):
        y=head.ycor()
        head.sety(y-20)
    if(head.direction=='right'):
        x=head.xcor()
        head.setx(x+20)
#event creating
s.listen()
s.onkey(MoveUp,'Up')
s.onkey(MoveDown,'Down')
s.onkey(MoveLeft,'Left')
s.onkey(MoveRight,'Right')
s.onkey(MoveStop,'space')
#mainloop
while True:
    #to update the screen
    s.update()
    #check collision with  border
    if (head.xcor()>290):
        head.setx(-290)
    if(head.xcor()<-290):
        head.setx(290)
    if(head.ycor()>290):
        head.sety(-290)
    if(head.ycor()<-290):
        head.sety(290)
    #check collision with  food
    if(head.distance(food)<20):
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)
        #increase the body snake
        body=turtle.Turtle()
        body.speed(0)
        body.penup()
        body.shape('square')
        body.color('red')
        bodies.append(body) #append the new body in list
        sc=sc+10
        delay=delay-0.001 #incease the speed
        if(sc>hc):
            hc=sc #update the highest score
        sb.clear()
        sb.write("Dcore:{}    |    Highest Score:{}".format(sc,hc))
    #move snake body
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
        x=head.xcor()
        y=head.ycor()
        bodies[0].goto(x,y)
    Move()  
    for body in bodies:
        if body.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.direction='stop'
            #hide bodies
            for body in bodies:
                body.ht()
            bodies.clear()
            sc=0
            delay=0.1
            sb.clear()
            sb.write("Score:{}  |  Highest Score:{}".format(sc,hc))
    time.sleep(delay)
s.mainloop




                







            





        
        
































