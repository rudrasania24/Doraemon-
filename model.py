import turtle as t

t.speed(10)

# Head
t.pensize(3)
t.penup()
t.goto(0, -150)
t.pendown()
t.color("blue")
t.begin_fill()
t.circle(150)
t.end_fill()

# Face
t.penup()
t.goto(0, -120)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(120)
t.end_fill()

# Left Eye
t.penup()
t.goto(-40, 40)
t.pendown()
t.begin_fill()
t.circle(30)
t.end_fill()

# Right Eye
t.penup()
t.goto(40, 40)
t.pendown()
t.begin_fill()
t.circle(30)
t.end_fill()

# Left Eyeball
t.penup()
t.goto(-40, 55)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(10)
t.end_fill()

# Right Eyeball
t.penup()
t.goto(40, 55)
t.pendown()
t.begin_fill()
t.circle(10)
t.end_fill()

# Nose
t.penup()
t.goto(0, 20)
t.pendown()
t.color("red")
t.begin_fill()
t.circle(20)
t.end_fill()

# Mouth
t.penup()
t.goto(-70, -20)
t.setheading(-60)
t.pendown()
t.circle(80, 120)

# Left Whiskers
t.penup()
t.goto(-100, 0)
t.setheading(0)
t.pendown()
t.forward(60)

t.penup()
t.goto(-100, -30)
t.pendown()
t.forward(60)

t.penup()
t.goto(-100, 30)
t.pendown()
t.forward(60)

# Right Whiskers
t.penup()
t.goto(100, 0)
t.setheading(180)
t.pendown()
t.forward(60)

t.penup()
t.goto(100, -30)
t.pendown()
t.forward(60)

t.penup()
t.goto(100, 30)
t.pendown()
t.forward(60)

# Collar
t.penup()
t.goto(-70, -100)
t.pendown()
t.color("red")
t.pensize(20)
t.forward(140)

# Bell
t.penup()
t.goto(0, -120)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(20)
t.end_fill()

t.hideturtle()
t.done()