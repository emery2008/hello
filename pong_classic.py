import turtle



window = turtle.Screen()
window.title("Pong Arcade: Classic Edition")
window.bgcolor("black")
window.setup(width=800, height=600)
window.tracer(0)

start_message = turtle.Turtle()
start_message.speed(0)
start_message.color("white")
start_message.penup()
start_message.hideturtle()

start_message.goto(0, 180)
start_message.write("PONG ARCADE",
                    align="center",
                    font=("Courier", 30, "bold"))

start_message.goto(0, 130)
start_message.write("CLASSIC EDITION",
                    align="center",
                    font=("Courier", 18, "normal"))

start_message.goto(0, 60)
start_message.write("HOW TO PLAY",
                    align="center",
                    font=("Courier", 18, "bold"))

start_message.goto(0, 20)
start_message.write("Left Player: W / S",
                    align="center",
                    font=("Courier", 14, "normal"))

start_message.goto(0, -10)
start_message.write("Right Player: UP / DOWN",
                    align="center",
                    font=("Courier", 14, "normal"))

start_message.goto(0, -100)
start_message.write("PRESS SPACE TO START",
                    align="center",
                    font=("Courier", 20, "bold"))

# Left paddle
left_paddle = turtle.Turtle()
left_paddle.shape("square")
left_paddle.color("white")
left_paddle.shapesize(stretch_wid=5, stretch_len=1)
left_paddle.penup()
left_paddle.goto(-350, 0)

# Right paddle
right_paddle = turtle.Turtle()
right_paddle.shape("square")
right_paddle.color("white")
right_paddle.shapesize(stretch_wid=5, stretch_len=1)
right_paddle.penup()
right_paddle.goto(350, 0)


ball = turtle.Turtle()
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)

ball.dx = 2
ball.dy = 2

left_score = 0
right_score = 0


# Left paddle movement
def left_paddle_up():
    y = left_paddle.ycor()
    if y < 250:
        left_paddle.sety(y + 20)

def left_paddle_down():
    y = left_paddle.ycor()
    if y > -250:
        left_paddle.sety(y - 20)

# Right paddle movement
def right_paddle_up():
    y = right_paddle.ycor()
    if y < 250:
        right_paddle.sety(y + 20)

def right_paddle_down():
    y = right_paddle.ycor()
    if y > -250:
        right_paddle.sety(y - 20)

def restart_game():
    global left_score, right_score, game_running

    left_score = 0
    right_score = 0

    ball.goto(0, 0)
    ball.dx = 2
    ball.dy = 2

    left_paddle.goto(-350, 0)
    right_paddle.goto(350, 0)

    score.clear()
    score.goto(0, 260)
    game_running = True


    score.write(f"{left_score}       {right_score}",
                align="center",
                font=("Courier", 24, "normal"))

    
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.penup()
score.hideturtle()
score.goto(0, 260)

# Display scores
score.write(f"{left_score}       {right_score}",
            align="center",
            font=("Courier", 24, "normal"))

def start_game():
    global game_running

    start_message.clear()
    game_running = True

    
# Keyboard controls
window.listen()

window.onkeypress(start_game, "space")
window.onkeypress(left_paddle_up, "w")
window.onkeypress(left_paddle_down, "s")
window.onkeypress(right_paddle_up, "Up")
window.onkeypress(right_paddle_down, "Down")
window.onkeypress(restart_game, "r")


game_running = False

while True:

    window.update()

    if game_running:

    # Move the ball
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

    # Bounce off top and bottom walls
    if ball.ycor() > 290:
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.dy *= -1

    if (ball.xcor() >= 330
            and abs(ball.ycor() - right_paddle.ycor()) < 60
            and ball.dx > 0):
        ball.setx(330)
        ball.dx *= -1

    # Bounce off left paddle
    if (ball.xcor() <= -330
            and abs(ball.ycor() - left_paddle.ycor()) < 60
            and ball.dx < 0):
        ball.setx(-330)
        ball.dx *= -1

     # Right player misses the ball
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        left_score += 1

    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        right_score += 1

    score.clear()
    score.write(f"{left_score}       {right_score}",
                align="center",
                font=("Courier", 24, "normal"))

    if left_score == 5:
        score.goto(0, 0)
        score.write("LEFT PLAYER WINS!",
                    align="center",
                    font=("Courier", 24, "normal"))
        break

    if right_score == 5:
        score.goto(0, 0)
        score.write("RIGHT PLAYER WINS!",
                    align="center",
                    font=("Courier", 24, "normal"))
        break


turtle.done()

