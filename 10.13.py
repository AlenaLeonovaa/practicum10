import turtle


def draw_triangle(x1, y1, x2, y2, x3, y3, color):
    """
    Draws a filled triangle with black outline.
    Coordinates specify the three vertices.
    """
    t.penup()
    t.goto(x1, y1)
    t.pendown()

    t.color(color)
    t.begin_fill()
    t.goto(x2, y2)
    t.goto(x3, y3)
    t.goto(x1, y1)
    t.end_fill()


def draw_square(x, y, size, color1, color2):
    """
    Draws a square split diagonally into two colored triangles.
    Bottom-left triangle gets color1, top-right triangle gets color2.
    """
    draw_triangle(
        x, y,
        x + size, y,
        x, y + size,
        color1
    )

    draw_triangle(
        x + size, y,
        x + size, y + size,
        x, y + size,
        color2
    )


def draw_tile_pattern(rows, cols, size):
    """
    Creates a checkerboard pattern of squares.
    Each square is divided into two triangles with alternating colors.
    """
    for row in range(rows):
        for col in range(cols):
            curr_x = col * size
            curr_y = row * size

            if (row + col) % 2 == 0:
                draw_square(curr_x, curr_y, size, '#66ccff', '#ff99cc')
            else:
                draw_square(curr_x, curr_y, size, '#0000ff', '#ff69b4')


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.setup(600, 600)
    screen.tracer(0)

    t = turtle.Turtle()
    t.speed(0)

    draw_tile_pattern(5, 5, 50)

    screen.update()
    screen.mainloop()
    