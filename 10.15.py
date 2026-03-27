import turtle
import random

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("#000033")
screen.tracer(0)

t = turtle.Turtle()


def draw_stars(count):
    """Draws random white dots representing stars."""
    t.penup()
    t.color("white")
    for _ in range(count):
        x = random.randint(-400, 400)
        y = random.randint(-100, 300)
        t.goto(x, y)
        t.dot(random.randint(2, 4))


def draw_window(x, y, size):
    """Draws a single window, randomly lit or dark."""
    t.penup()
    t.goto(x, y)
    t.pendown()

    is_lit = random.choice([True, False])
    t.color("yellow" if is_lit else "#1a1a1a")

    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()


def draw_building(x, y, width, height):
    """Draws a single building silhouette with windows."""
    t.penup()
    t.goto(x, y)
    t.color("black")
    t.pendown()
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()

    window_size = 10
    padding = 10
    cols = width // (window_size + padding)  # количество окон по горизонтали
    rows = height // (window_size + padding)  # по вертикали

    for r in range(rows - 1):
        for c in range(cols - 1):
            wx = x + padding + c * (window_size + padding)
            wy = y + padding + r * (window_size + padding)
            draw_window(wx, wy, window_size)


def main():
    """Assembles the night city landscape."""
    draw_stars(100)

    current_x = -400
    while current_x < 400:
        b_width = random.randint(60, 100)
        b_height = random.randint(150, 450)

        draw_building(current_x, -300, b_width, b_height)

        current_x += b_width

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
