import turtle
import random

screen = turtle.Screen()
screen.bgcolor("Light blue")
screen.title("Catch The Turtle")
FONT = ('Arial', 24, 'bold')
score = 0
game_over = False

turtle_list = []

score_turtle = turtle.Turtle()

countdown_turtle = turtle.Turtle()

restart_turtle = turtle.Turtle()
restart_turtle.hideturtle()


x_coordinates = [-20, -10, 0, 10, 20]
y_coordinates = [20, 10, 0, -10]

grid_size = 10


def setup_score_turtle():
    score_turtle.penup()
    score_turtle.hideturtle()
    score_turtle.color("Dark blue")

    top_height = screen.window_height() / 2
    y = top_height * 0.9
    score_turtle.setpos(0, y)
    score_turtle.write(arg="Score: 0", move=False, align="center", font=FONT)


def make_turtle(x, y):
    t = turtle.Turtle()

    def handle_click(x, y):
        global score
        score += 1
        score_turtle.clear()
        score_turtle.write(arg=f"Score: {score}", move=False, align="center", font=FONT)

    t.onclick(handle_click)
    t.penup()
    t.shape("turtle")
    t.shapesize(2, 2)
    t.color("Dark green")
    t.goto(x * grid_size, y * grid_size)
    turtle_list.append(t)


def setup_turtles():
    for x in x_coordinates:
        for y in y_coordinates:
            make_turtle(x, y)


def hide_turtles():
    for t in turtle_list:
        t.hideturtle()


def show_turtle_randomly():
    if not game_over:
        hide_turtles()
        random.choice(turtle_list).showturtle()
        screen.ontimer(show_turtle_randomly, 500)


def countdown(time):
    global game_over
    countdown_turtle.penup()
    countdown_turtle.hideturtle()
    top_height = screen.window_height() / 2
    y = top_height * 0.9
    countdown_turtle.setpos(0, y - 30)

    countdown_turtle.clear()

    if time > 0:
        countdown_turtle.write(arg=f"Time: {time}", move=False, align="center", font=FONT)
        screen.ontimer(lambda: countdown(time - 1), 1000)
    else:
        game_over = True
        countdown_turtle.clear()
        hide_turtles()
        countdown_turtle.write(arg="Game Over", move=False, align="center", font=FONT)
        show_restart_button()


def show_restart_button():
    restart_turtle.clear()
    restart_turtle.penup()
    restart_turtle.goto(-70, -70)
    restart_turtle.pendown()

    restart_turtle.color("white")
    restart_turtle.begin_fill()
    for _ in range(2):
        restart_turtle.forward(140)
        restart_turtle.left(90)
        restart_turtle.forward(50)
        restart_turtle.left(90)
    restart_turtle.end_fill()
    restart_turtle.penup()

    restart_turtle.goto(0, -50)
    restart_turtle.color("Dark blue")
    restart_turtle.write("Restart", align="center", font=FONT)

    restart_turtle.shape("square")
    restart_turtle.shapesize(stretch_wid=2.5, stretch_len=7)
    restart_turtle.fillcolor("")
    restart_turtle.goto(0, -45)
    restart_turtle.showturtle()
    restart_turtle.onclick(lambda x, y: restart_game())


def restart_game():
    global score, game_over, turtle_list
    score = 0
    game_over = False

    score_turtle.clear()
    countdown_turtle.clear()
    restart_turtle.clear()
    restart_turtle.hideturtle()

    for t in turtle_list:
        t.hideturtle()
    turtle_list.clear()

    start_game_up()


def start_game_up():
    turtle.tracer(0)
    setup_score_turtle()
    setup_turtles()
    hide_turtles()
    show_turtle_randomly()
    countdown(10)
    turtle.tracer(1)


start_game_up()
turtle.mainloop()
