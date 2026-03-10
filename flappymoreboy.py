import tkinter as tk
import random as r
import PIL


root = tk.Tk()
root.withdraw()

pipeGap = pipeGap = r.randint(220, 300)

gamerunning = True

bird = tk.Toplevel()
bird.overrideredirect(True)
bird.geometry("45x40+100+300")
bird.update_idletasks()

def Load(path, w, h):
    img = PIL.Image.open(path)
    img = img.resize((w, h))
    return PIL.Photoimage(img)

bird_img = Load("bird.png",40,40)
pipeup_img = Load("pipeup.img",40,40)
pipedown_img = Load("pipedown.img", 40,40)

'''
bird_img = Image.open("bird.png")
bird_img = bird_img.resize((40,40))
bird_img = ImageTK.PhotoImage(bird_img)
pipeup_img = Image.open("pipeup.png")
pipedown_img = Image.open("pipedown.png")
cloud_img = tk.PhotoImage(file="cloud.png")
'''


bird_label = tk.Label(bird, image=bird_img, borderwidth=0)
bird_label.pack()

widthscreen = root.winfo_screenwidth()
heightscreen = root.winfo_screenheight()

bird_speed = 0
pipes = []
clouds = []
score = 0

last_pipe_x = widthscreen
pipeDistance = 350

start = tk.Toplevel()
start.geometry("300x200+500+300")

tk.Label(start, text="FLAPPY BIRD", font=("Arial", 20)).pack(pady=20)


def startGame():
    start.destroy()
    loop()


tk.Button(start, text="START", command=startGame).pack()


def pipePlacement():
    global last_pipe_x

    pipe1 = r.randint(150, heightscreen - 150)

    top = pipe1 - pipeGap // 2
    bottom = heightscreen - (pipe1 + pipeGap // 2)

    farx = widthscreen

    topscreen = tk.Toplevel()
    topscreen.overrideredirect(True)
    topscreen.geometry(f"60x{top}+{farx}+0")

    bottomscreen = tk.Toplevel()
    bottomscreen.overrideredirect(True)
    bottomscreen.geometry(f"60x{bottom}+{farx}+{pipe1 + pipeGap // 2}")

    tk.Label(topscreen, image=pipeup_img, borderwidth=0).pack()
    tk.Label(bottomscreen, image=pipedown_img, borderwidth=0).pack()

    pipes.append((topscreen, bottomscreen))

    last_pipe_x = farx


def spawnCloud():
    y = r.randint(50, 200)

    cloud = tk.Toplevel()
    cloud.overrideredirect(True)
    cloud.geometry(f"120x60+{widthscreen}+{y}")

    label = tk.Label(cloud, image=cloud_img, borderwidth=0)
    label.pack()

    clouds.append(cloud)


def moveClouds():
    global clouds
    newclouds = []

    for cloud in clouds:

        x = cloud.winfo_x() - 2
        y = cloud.winfo_y()

        if x < -150:
            cloud.destroy()
        else:
            cloud.geometry(f"+{x}+{y}")
            newclouds.append(cloud)

    clouds = newclouds


'''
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





    for pipe in pipes:
        for pos in pipe:
            posx = pos.winfo_x() - 5
            posy = pos.winfo_y()
            pos.geometry(f"+{posx}+{posy}")
            '''


def pipemove():
    global pipes
    newpipes = []

    for top, bottom in pipes:

        x = top.winfo_x() - 5
        y = bottom.winfo_y()

        if x + top.winfo_width() < 0:
            top.destroy()
            bottom.destroy()
        else:
            top.geometry(f"+{x}+0")
            bottom.geometry(f"+{x}+{y}")
            newpipes.append((top, bottom))

    pipes = newpipes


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


'''
def gameover():
    global gamerunning
    gamerunning = False
    bird.destroy()

    over = tk.Toplevel()
    over.geometry("300x200+500+300")

    tk.Label(over, text="GAME OVER", font=("Arial", 20)).pack(pady=20)
    tk.Label(over, text=f"Score: {score}").pack()

    tk.Button(over, text="Close", command=root.destroy).pack()
    '''

bird_x = 100
bird_y = 300


def birdfly():
    global bird_speed, bird_y, bird_x
    global bird
    bird_speed += 0.7

    bird_y += bird_speed
    bird.geometry(f"40x40" + "+" + str(bird_x) + "+" + str(int(bird_y)))


def jump(event):
    global bird_speed
    bird_speed = -12


bird.bind("<space>", jump)
bird.focus_force()

ile = 0


def loop():
    global ile

    if r.randint(1, 200) == 1:
        spawnCloud()

    if gamerunning:
        birdfly()
        pipemove()
        collision()
        moveClouds()

        ile += 1

        if ile > 70:
            pipePlacement()
            ile = 0
    else:
        gameover()

    root.after(30, loop)


pipePlacement()
root.mainloop()


