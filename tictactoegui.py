from tkinter import *
import random

def next_turn(row, column):
    global player
    if buttons[row][column]['text'] == "" and check_winner() is False:
        buttons[row][column]['text'] = player
        if check_winner() is False:
            player = players[1] if player == players[0] else players[0]
            label.config(text=player + " turn")
        elif check_winner() is True:
            label.config(text=player + " wins")
        elif check_winner() == "Tie":
            label.config(text="Tie!")

def check_winner():
    # check rows
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            buttons[row][0].config(bg="green")
            buttons[row][1].config(bg="green")
            buttons[row][2].config(bg="green")
            return True

    # check columns
    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            buttons[0][column].config(bg="green")
            buttons[1][column].config(bg="green")
            buttons[2][column].config(bg="green")
            return True

    # check diagonals
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        buttons[0][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][2].config(bg="green")
        return True

    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        buttons[0][2].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][0].config(bg="green")
        return True

    # check tie
    elif empty_spaces() is False:
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="#F5E6A8")
        return "Tie"
    else:
        return False

def empty_spaces():
    spaces = 9
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != "":
                spaces -= 1
    return spaces != 0

def new_game():
    global player
    player = random.choice(players)
    label.config(text=player + " turn")
    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="gray15")

window = Tk()
window.title("tictactoe")
window.config(bg="gray20")

players = ["X", "O"]
player = random.choice(players)

buttons = [[0,0,0],
           [0,0,0],
           [0,0,0]]

label = Label(window,
              text=player + " turn",
              font=('consolas',40),
              bg="gray20",
              fg="white")
label.pack(side="top")

reset_button = Button(window,
                      text="Restart",
                      font=('consolas',20),
                      bg="gray20",
                      fg="white",
                      activebackground="gray30",
                      activeforeground="white",
                      command=new_game)
reset_button.pack(side="top")

frame = Frame(window, bg="gray20")
frame.pack()

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(
            frame,
            text="",
            font=('consolas',40),
            width=5,
            height=2,
            bg="gray15",
            fg="white",
            activebackground="gray30",  
            activeforeground="white",
            command=lambda row=row, column=column: next_turn(row, column)
        )
        buttons[row][column].grid(row=row, column=column)

window.mainloop()
