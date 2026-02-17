from tkinter import *
import random

players = ["X", "O"]
player = random.choice(players)
x_score = 0
o_score = 0

def next_turn(row, column):
    global player, x_score, o_score
    if buttons[row][column]['text'] == "" and check_winner() is False:
        buttons[row][column]['text'] = player
        result = check_winner()
        if result is True:
            if player == "X":
                x_score += 1
            else:
                o_score += 1
            label.config(text=player + " wins")
            score_label.config(text=f"X: {x_score}    O: {o_score}")
        elif result == "Tie":
            label.config(text="Tie!")
        else:
            player = players[1] if player == players[0] else players[0]
            label.config(text=player + " turn")

def check_winner():
    # check row
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            highlight_win([(row,0),(row,1),(row,2)])
            return True
    # check column
    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            highlight_win([(0,column),(1,column),(2,column)])
            return True
    # chrck diagonal
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        highlight_win([(0,0),(1,1),(2,2)])
        return True
    if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        highlight_win([(0,2),(1,1),(2,0)])
        return True
    # check tie
    if not empty_spaces():
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="#E8D8A8") 
        return "Tie"
    return False

def highlight_win(positions):
    for row, column in positions:
        buttons[row][column].config(bg="green")

def empty_spaces():
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] == "":
                return True
    return False

def new_game():
    global player
    player = random.choice(players)
    label.config(text=player + " turn")
    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="gray15")

def reset_score():
    global x_score, o_score
    x_score = 0
    o_score = 0
    score_label.config(text="X: 0    O: 0")

window = Tk()
window.title("Tic-Tac-Toe")
window.config(bg="black")
window.geometry("400x500")
window.resizable(False, False)

label = Label(window,
              text=player + " turn",
              font=('consolas',30),
              bg="black",
              fg="white")
label.pack(pady=10)

score_label = Label(window,
                    text="X: 0    O: 0",
                    font=('consolas',20),
                    bg="black",
                    fg="white")
score_label.pack(pady=5)

button_frame = Frame(window, bg="black")
button_frame.pack(pady=10)

reset_button = Button(button_frame,
                      text="Restart",
                      font=('consolas',15),
                      bg="gray20",
                      fg="white",
                      activebackground="gray30",
                      activeforeground="white",
                      width=10,
                      command=new_game)
reset_button.grid(row=0, column=0, padx=10)

score_reset_button = Button(button_frame,
                            text="Reset Score",
                            font=('consolas',15),
                            bg="gray20",
                            fg="white",
                            activebackground="gray30",
                            activeforeground="white",
                            width=12,
                            command=reset_score)
score_reset_button.grid(row=0, column=1, padx=10)

frame = Frame(window, bg="black")
frame.pack(expand=True, fill="both", padx=20, pady=20)

buttons = [[0,0,0],
           [0,0,0],
           [0,0,0]]

for i in range(3):
    frame.grid_rowconfigure(i, weight=1)
    frame.grid_columnconfigure(i, weight=1)

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(
            frame,
            text="",
            font=('consolas',25),
            bg="gray15",
            fg="white",
            activebackground="gray30",
            activeforeground="white",
            command=lambda row=row, column=column: next_turn(row, column)
        )
        buttons[row][column].grid(row=row, column=column, sticky="nsew", padx=5, pady=5)

window.mainloop()