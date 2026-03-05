import tkinter as tk
import random as r

root = tk.Tk()
root.withdraw()
pipeGap = r.randint(100 , 350)
gamerunning = True
bird = tk.Toplevel()
bird.overrideredirect(True)
bird.geometry("45x40+100+300")
bird.configure(background="orange")
bird.update_idletasks()
widthscreen = root.winfo_screenwidth()
heightscreen = root.winfo_screenheight()

bird_speed = 0
pipes = []

def pipePlacement():
    pipe1 = r.randint(200, heightscreen-200)
    top = pipe1 - pipeGap//2
    bottom = pipe1 - pipeGap//2
    bottomY = heightscreen - bottom
    farx = widthscreen - pipeGap//2


    topscreen = tk.Toplevel()
    topscreen.overrideredirect(True)
    topscreen.geometry(f"60x{top}+800+0")

    bottomscreen = tk.Toplevel()
    bottomscreen.overrideredirect(True)
    bottomscreen.geometry(f"60x{bottom}+800+{bottomY}")


    topscreen.configure(background="green")
    bottomscreen.configure(background="green")
    pipes.append((topscreen, bottomscreen))
    topscreen.resizable(False, False)
    bottomscreen.resizable(False, False)

def pipemove():
    pipee = []
    global pipes

    for top, bottom in pipes:
        x3 = top.winfo_x() - 5
        y3 = bottom.winfo_y()

        top.geometry(f"+{x3}+0")
        bottom.geometry(f"+{x3}+{y3}")




    '''
    for pipe in pipes:
        for pos in pipe:
            posx = pos.winfo_x() - 5
            posy = pos.winfo_y()
            pos.geometry(f"+{posx}+{posy}")
            '''




def collision():
    x = bird.winfo_x()
    y = bird.winfo_y()
    x2 = x + 40
    y2 = y + 40

    for pipe in pipes:
        for pos in pipe:
            posx = pos.winfo_x()
            posy = pos.winfo_y()
            pox2 = posx + pos.winfo_width()
            poy2 = posy + pos.winfo_height()

            if x < pox2 and x2 > posx and y < poy2 and y2 > poy2:
                gameover()


def gameover():
    global gamerunning
    gamerunning = False
    bird.destroy()


bird_x = 100
bird_y = 300

def birdfly():
    global bird_speed, bird_y, bird_x
    global bird
    bird_speed += 0.7

    bird_y  += bird_speed
    bird.geometry(f"40x40"+"+"+ str(bird_x)+"+"+str(int(bird_y)))

def jump(event):
    global bird_speed
    bird_speed = -12

bird.bind("<space>", jump)
bird.focus_force()

def loop():
    if gamerunning:
        birdfly()
        pipemove()
        collision()

        if r.randint(1,30) == 1:
            pipePlacement()
    else:
        gameover()

    root.after(30,loop)

pipePlacement()
loop()
root.mainloop()


