import turtle


def initialize_turtle(): #setup and return a turtle object
    pen = turtle.Turtle()
    pen.speed(10)
    turtle.bgcolor("black")  
    pen.shape("turtle")
    pen.pensize(2)
    return pen

def finish_turtle():
    turtle.done()
    return
    

def draw_square(pen):
    pen.color("yellow")
    pen.forward(100)
    pen.right(90)
    pen.forward(100)
    pen.right(90)
    pen.forward(100)
    pen.right(90)
    pen.forward(100)
    pen.right(90)
    return

def draw_attractive_design(pen):
    file = open('turtle.txt', 'r')
    lines = file.readlines()
    for line in lines:
        if "color" in line:
            color = line.strip().removeprefix('color,')
            pen.color(color)
        elif "right" in line:
            length = line.strip().removeprefix('right,')
            pen.right(int(length))
        elif "forward" in line:
            length = line.strip().removeprefix('forward,')
            pen.forward(int(length))


turtle_pen = initialize_turtle()
draw_square(turtle_pen)
draw_attractive_design(turtle_pen)
finish_turtle()

"""
Credit and References:
In the making of this excercise code and inspiration is taken from:
1. https://allinpython.com/top-5-awesome-python-turtle-graphics/
2. https://github.com/jassics/python-for-cybersecurity/blob/3a927506d9c8d661e08ea22da81af3c26abd43fb/real_world_examples/turtle-examples/square-turtle.py
3. Kunal Chawla's programming course in udacity
"""

