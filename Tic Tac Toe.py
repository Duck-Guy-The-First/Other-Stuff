import tkinter

def set_tile(row, column):
    global currPlayer

    if(board[row][column]["text"]!=""):
        return

    board[row][column]["text"]=currPlayer

    if(currPlayer==playerO):
        currPlayer=playerX
    else:
        currPlayer=playerO

    label["text"]=currPlayer+"'s turn"

    checkWinner()

def checkWinner():
    global turns, gameOver
    turns += 1

    for row in range(3):
        if (board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"]
            and board[row][0]["text"] != ""):
            label.config(text=board[row][0]["text"] + " is the winner", foreground=colorYellow)
            for column in range(3):
                board[row][column].config(foreground=colorYellow, background=color_lightGray)
            gameOver = True
            return

    for column in range(3):
        if (board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"]
            and board[0][column]["text"] != ""):
            label.config(text=board[0][column]["text"] + " is the winner", foreground=colorYellow)
            for row in range(3):
                board[row][column].config(foreground=colorYellow, background=color_lightGray)
            gameOver = True
            return

    if (board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"]
        and board[0][0]["text"] != ""):
        label.config(text=board[0][0]["text"] + " is the winner", foreground=colorYellow)
        for i in range(3):
            board[i][i].config(foreground=colorYellow, background=color_lightGray)
        gameOver = True
        return

    if (board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"]
        and board[0][2]["text"] != ""):
        label.config(text=board[0][2]["text"] + " is the winner", foreground=colorYellow)
        for i in range(3):
            board[i][2 - i].config(foreground=colorYellow, background=color_lightGray)
        gameOver = True
        return

    if turns == 9 and not gameOver:
        label.config(text="It's a draw!", foreground=colorYellow)
        gameOver = True

def new_game():
    global turns, gameOver
    
    turns=0
    gameOver=False

    label.config(text=currPlayer+"'s turn", foreground="white")

    for row in range(3):
        for column in range(3):
            board[row][column].config(text="", foreground=colorBlue, background=colorGray)

playerX="X"
playerO="O"
currPlayer=playerX
board=[[0, 0, 0],
       [0, 0, 0],
       [0, 0, 0]]

colorBlue="#4584b6"
colorYellow="#ffde57"
colorGray="#343434"
color_lightGray="#646464"

turns=0
gameOver=False

window=tkinter.Tk()
window.title("Tic Tac Toe")
window.resizable(False, False)

frame=tkinter.Frame(window)
label=tkinter.Label(frame, text=currPlayer+"'s turn", font=("Consolas", 20), background=colorGray,
                    foreground="white")

label.grid(row=0, column=0, columnspan=3, sticky="we")

for row in range(3):
    for column in range(3):
        board[row][column]=tkinter.Button(frame, text="", font=("Consolas", 50, "bold"),
                                          background=colorGray, foreground=colorBlue, width=4, height=1,
                                          command=lambda row=row, column=column: set_tile(row, column))
        board[row][column].grid(row=row+1, column=column)



button=tkinter.Button(frame, text="restart", font=("Consolas", 20), background=colorGray,
                      foreground="white", command=new_game)
button.grid(row=4, column=0, columnspan=3, sticky="we")

frame.pack()



window.update()
windowWidth=window.winfo_width()
windowHeight=window.winfo_height()  
screenWidth=window.winfo_screenwidth()
screenHeight=window.winfo_screenheight()

windowX=int((screenWidth/2)-(windowWidth/2))
windowY=int((screenHeight/2)-(windowHeight/2))

window.geometry(f"{windowWidth}x{windowHeight}+{windowX}+{windowY}")

window.mainloop()