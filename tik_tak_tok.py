from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("500x600")
root.title("Tic Tac Toe")

# ---------------- PLAYER NAMES ----------------

player1 = input("Enter name of Player 1: ")
player2 = input("Enter name of Player 2: ")

players = {
    "X": player1,
    "O": player2
}

frame1 = Frame(root)
frame1.pack()

titlelabel = Label(
    frame1,
    text="TIC TAC TOE",
    font=("arial", 30),
    bg="yellow"
)
titlelabel.pack()

turnlabel = Label(
    frame1,
    text=player1 + "'s turn (X)",
    font=("arial", 15)
)
turnlabel.pack()

frame2 = Frame(root)
frame2.pack()

board = {
    1: " ", 2: " ", 3: " ",
    4: " ", 5: " ", 6: " ",
    7: " ", 8: " ", 9: " "
}

turn = "X"
game_over = False


# ---------------- CHECK WINNER ----------------

def checkforwin(player):

    winning_combinations = [
        (1, 2, 3),
        (4, 5, 6),
        (7, 8, 9),
        (1, 4, 7),
        (2, 5, 8),
        (3, 6, 9),
        (1, 5, 9),
        (3, 5, 7)
    ]

    for combination in winning_combinations:

        if (board[combination[0]] == player and
            board[combination[1]] == player and
            board[combination[2]] == player):

            return True

    return False


# ---------------- CHECK DRAW ----------------

def checkdraw():

    for position in board:

        if board[position] == " ":
            return False

    return True


# ---------------- RESET GAME ----------------

def reset_game():

    global turn
    global game_over

    # Reset board dictionary
    for position in board:
        board[position] = " "

    # Reset all buttons
    button1["text"] = " "
    button2["text"] = " "
    button3["text"] = " "
    button4["text"] = " "
    button5["text"] = " "
    button6["text"] = " "
    button7["text"] = " "
    button8["text"] = " "
    button9["text"] = " "

    # Player 1 starts again
    turn = "X"
    game_over = False

    turnlabel["text"] = player1 + "'s turn (X)"


# ---------------- PLAY AGAIN ----------------

def play_again():

    answer = messagebox.askyesno(
        "Play Again?",
        "Do you want to play again?"
    )

    if answer:
        reset_game()
    else:
        root.destroy()


# ---------------- PLAY GAME ----------------

def play(event):

    global turn
    global game_over

    if game_over:
        return

    button = event.widget

    # Find which button was clicked

    if button == button1:
        clicked = 1

    elif button == button2:
        clicked = 2

    elif button == button3:
        clicked = 3

    elif button == button4:
        clicked = 4

    elif button == button5:
        clicked = 5

    elif button == button6:
        clicked = 6

    elif button == button7:
        clicked = 7

    elif button == button8:
        clicked = 8

    elif button == button9:
        clicked = 9

    # Don't allow an already-used box

    if button["text"] == " ":

        # Put X or O on the button
        button["text"] = turn

        # Put X or O in board
        board[clicked] = turn

        # ---------------- CHECK WINNER ----------------

        if checkforwin(turn):

            winner = players[turn]

            turnlabel["text"] = "Winner: " + winner

            messagebox.showinfo(
                "Game Over",
                "Congratulations " + winner + "! 🎉\n\n"
                + winner + " won the game!"
            )

            game_over = True

            # Ask to play again
            play_again()

            return

        # ---------------- CHECK DRAW ----------------

        if checkdraw():

            turnlabel["text"] = "Game Draw!"

            answer = messagebox.askyesno(
                "Game Draw",
                "It's a draw! 🤝\n\n"
                "Do you want to try again?"
            )

            if answer:
                reset_game()
            else:
                root.destroy()

            return

        # ---------------- CHANGE TURN ----------------

        if turn == "X":
            turn = "O"

        else:
            turn = "X"

        turnlabel["text"] = players[turn] + "'s turn (" + turn + ")"


# ---------------- BUTTONS ----------------

button1 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button1.grid(row=0, column=0)
button1.bind("<Button-1>", play)


button2 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button2.grid(row=0, column=1)
button2.bind("<Button-1>", play)


button3 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button3.grid(row=0, column=2)
button3.bind("<Button-1>", play)


button4 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button4.grid(row=1, column=0)
button4.bind("<Button-1>", play)


button5 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button5.grid(row=1, column=1)
button5.bind("<Button-1>", play)


button6 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button6.grid(row=1, column=2)
button6.bind("<Button-1>", play)


button7 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button7.grid(row=2, column=0)
button7.bind("<Button-1>", play)


button8 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button8.grid(row=2, column=1)
button8.bind("<Button-1>", play)


button9 = Button(
    frame2,
    text=" ",
    width=4,
    height=2,
    font=("arial", 30),
    bg="green",
    relief=RAISED,
    borderwidth=5
)
button9.grid(row=2, column=2)
button9.bind("<Button-1>", play)


root.mainloop()