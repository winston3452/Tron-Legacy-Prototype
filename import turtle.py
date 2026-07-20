
import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.title("Tron Game")
screen.bgcolor("black")

# Create player 1
player1 = turtle.Turtle()
player1.speed(0)
player1.color("blue")
player1.shape("square")
player1.penup()
player1.goto(-200, 0)
player1.direction = "stop"

# Create player 2
player2 = turtle.Turtle()
player2.speed(0)
player2.color("red")
player2.shape("square")
player2.penup()
player2.goto(200, 0)
player2.direction = "stop"

# Create the key bindings for player 1
def go_up1():
    player1.direction = "up"

def go_down1():
    player1.direction = "down"

def go_left1():
    player1.direction = "left"

def go_right1():
    player1.direction = "right"

screen.listen()
screen.onkeypress(go_up1, "w")
screen.onkeypress(go_down1, "s")
screen.onkeypress(go_left1, "a")
screen.onkeypress(go_right1, "d")

# Move player 2 randomly, avoiding player 1
def move_player2():
    directions = ["up", "down", "left", "right"]
    
    # Check if player 1 is nearby
    if player2.distance(player1) < 100:
        # Calculate the angle between player 1 and player 2
        angle = player2.towards(player1)
        
        # Choose a direction that will move player 2 away from player 1
        if angle < 0:
            direction = random.choice(["up", "right"])
        else:
            direction = random.choice(["up", "left"])
    else:
        # Choose a random direction
        direction = random.choice(directions)
    
    player2.direction = direction

    # Call this function again after a fixed interval of time
    screen.ontimer(move_player2, 750)

move_player2()  # Start the random AI for player 2

# Move the players and add trails
def move_players():
    # Move player 1
    if player1.direction == "up":
        player1.sety(player1.ycor() + 10)
    elif player1.direction == "down":
        player1.sety(player1.ycor() - 10)
    elif player1.direction == "left":
        player1.setx(player1.xcor() - 10)
    elif player1.direction == "right":
        player1.setx(player1.xcor() + 10)

    player1.dot(20, "blue")  # Add trail dot for player 1

    # Move player 2
    if player2.direction == "up":
        player2.sety(player2.ycor() + 10)
    elif player2.direction == "down":
        player2.sety(player2.ycor() - 10)
    elif player2.direction == "left":
        player2.setx(player2.xcor() - 10)
    elif player2.direction == "right":
        player2.setx(player2.xcor() + 10)

    player2.dot(20, "red")  # Add trail dot for player 2

    if player2.xcor() > 370 or player2.xcor() < -370 or player2.ycor() > 370 or player2.ycor() < -370:
        print("Player 2 wins!")
        screen.bye()  # End the gamew

    # Check for collision between player 1 and player 2
    if player1.distance(player2) < 20:
        print("Player 1 wins!")
        screen.bye()  # End the game

    # Call this function again after a fixed interval of time
    screen.ontimer(move_players, 50)

# Call the move_players function to start the game
move_players()

screen.mainloop()

