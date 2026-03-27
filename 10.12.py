import turtle
import math


def rhombus(x, y, a, b):
    '''
    Function, drawing rhombus.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: side length of a rhombus
    :param b: the degree measure of one of the angles of a rhombus
    :return: None
    '''
    turtle.up()
    turtle.setposition(x, y)
    turtle.down()
    turtle.fillcolor('pink')
    turtle.begin_fill()
    b1 = 180 - b
    turtle.forward(a)
    turtle.left(b)
    turtle.forward(a)
    turtle.left(b1)
    turtle.forward(a)
    turtle.left(b)
    turtle.forward(a)
    turtle.left(b1)
    turtle.end_fill()


def triangle_ravnostoron(x, y, a):
    '''
    Function, drawing triangle_ravnostoron.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: side length of a triangle_ravnostoron
    :return: None
    '''
    turtle.up()
    turtle.goto(x, y)
    turtle.down()
    turtle.fillcolor('lightcoral')
    turtle.begin_fill()
    for n in range(3):
        turtle.forward(a)
        turtle.left(120)
    turtle.end_fill()


def triangle_ravnobedren(x, y, a, b):
    '''
    Function, drawing triangle_ravnobedren.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: the length of one side of a triangle_ravnobedren
    :param b: the length of second side of a triangle_ravnobedren
    :return: None
    '''
    turtle.up()
    turtle.goto(x, y)
    turtle.down()
    turtle.fillcolor('violet')
    turtle.begin_fill()
    turtle.forward(a)
    h = math.sqrt(b ** 2 - (a / 2) ** 2)
    angle = math.degrees(math.atan2(h, a / 2))
    turtle.left(180 - angle)
    turtle.forward(b)
    turtle.left(2 * angle)
    turtle.forward(b)
    turtle.end_fill()
    turtle.left(180 - angle)


def square(x, y, a):
    '''
    Function, drawing square.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: side length of a square
    :return: None
    '''
    turtle.up()
    turtle.setposition(x, y)
    turtle.down()
    turtle.fillcolor('hotpink')
    turtle.begin_fill()
    turtle.forward(a)
    turtle.right(90)
    turtle.forward(a)
    turtle.right(90)
    turtle.forward(a)
    turtle.right(90)
    turtle.forward(a)
    turtle.right(90)
    turtle.end_fill()


def rectangle(x, y, a, b):
    '''
    Function, drawing rectangle.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: the length of one side of a rectangle
    :param b: the length of second side of a rectangle
    :return: None
    '''
    turtle.up()
    turtle.setposition(x, y)
    turtle.down()
    turtle.fillcolor('plum')
    turtle.begin_fill()
    turtle.forward(a)
    turtle.right(90)
    turtle.forward(b)
    turtle.right(90)
    turtle.forward(a)
    turtle.right(90)
    turtle.forward(b)
    turtle.right(90)
    turtle.end_fill()


def triangle_pryamougoln(x, y, a, b):
    '''
    Function, drawing triangle_pryamougoln.
    :param x: upper left corner coordinate x
    :param y: upper left corner coordinate y
    :param a: the length of one side of a triangle_pryamougoln
    :param b: the length of second side of a triangle_pryamougoln
    :return: None
    '''
    turtle.up()
    turtle.setposition(x, y)
    turtle.down()
    turtle.fillcolor('skyblue')
    turtle.begin_fill()
    turtle.forward(a)
    turtle.left(90)
    turtle.forward(b)
    h = math.sqrt(a ** 2 + b ** 2)
    angle = math.degrees(math.atan2(b, a))
    turtle.left(90 + angle)
    turtle.forward(h)
    turtle.end_fill()


def fish():
    '''
    Fish function.
    :return: None
    '''
    turtle.setheading(160)
    triangle_ravnostoron(0, 150, 100)
    turtle.setheading(0)
    triangle_pryamougoln(0, 150, 120, 100)
    turtle.setheading(90)
    rectangle(120, 150, 100, 170)
    turtle.setheading(90)
    triangle_pryamougoln(290, 90, 60, 50)
    turtle.setheading(235)
    triangle_ravnobedren(220, 150, 100, 70)
    turtle.setheading(0)
    square(290, 170, 80)
    turtle.setheading(270)
    triangle_pryamougoln(290, 250, 80, 80)
    turtle.setheading(105)
    rhombus(270, 250, 60, 60)


if __name__ == '__main__':
    fish()


turtle.done()