import tkinter as tk
import random as r

root = tk.Tk()
root.withdraw()

widthscreen = root.winfo_screenwidth()
heightscreen = root.winfo_screenheight()

pipeGap = r.randint(220, 300)

gamerunning = False

pipes = []
score = 0
bird_angle = 0

# ---------------- SPRITES ----------------

def Load(path, scale=1):
    img = tk.PhotoImage(file=path)

    if scale > 1:
        img = img.zoom(scale, scale)
    elif scale < 1:
        inv = int(1/scale)
        img = img.subsample(inv, inv)

    return img

bird_img = Load("bird.png", 4)
pipeup_img = tk.PhotoImage(file="pipeup.png")
pipedown_img = tk.PhotoImage(file="pipedown.png")

# ---------------- BIRD ----------------

bird = None
bird_x = 100
bird_y = 300
bird_speed = 0

def createBird():
    global bird

    bird = tk.Toplevel()
    bird.overrideredirect(True)
    bird.geometry("56x40+100+300")

    label = tk.Label(bird, image=bird_img, borderwidth=0)
    label.pack()

    bird.bind("<space>", jump)
    bird.focus_force()

# ---------------- SCORE WINDOW ----------------

score_window = tk.Toplevel()
score_window.overrideredirect(True)
score_window.geometry(f"200x50+{widthscreen//2-100}+10")

score_label = tk.Label(score_window, text="Score: 0", font=("Arial", 20))
score_label.pack()


def scoreCheck():
    global score
    bx = bird.winfo_x()

    newpipes = []

    for top, bottom, passed in pipes:

        pipe_x = top.winfo_x()

        if not passed and pipe_x + top.winfo_width() < bx:
            score += 1
            score_label.config(text=str(score))
            passed = True

        newpipes.append((top, bottom, passed))

    pipes[:] = newpipes

# ---------------- START SCREEN ----------------

start = tk.Toplevel()
start.geometry("300x200+500+300")

tk.Label(start, text="FLAPPY BIRD", font=("Arial", 20)).pack(pady=20)

def startGame():
    global gamerunning

    start.destroy()
    createBird()

    gamerunning = True
    loop()

tk.Button(start, text="START", command=startGame).pack()

# ---------------- PIPES ----------------

def pipePlacement():

    pipe_center = r.randint(200, heightscreen-200)

    x = widthscreen
    pipe_width = 80

    # wysokoœæ górnej rury
    top_height = pipe_center - pipeGap//2

    # wysokoœæ dolnej rury
    bottom_y = pipe_center + pipeGap//2
    bottom_height = heightscreen - bottom_y

    # TOP PIPE
    top = tk.Toplevel()
    top.overrideredirect(True)
    top.geometry(f"{pipe_width}x{top_height}+{x}+0")
    top.configure(bg="green")

    # BOTTOM PIPE
    bottom = tk.Toplevel()
    bottom.overrideredirect(True)
    bottom.geometry(f"{pipe_width}x{bottom_height}+{x}+{bottom_y}")
    bottom.configure(bg="green")

    pipes.append((top, bottom, False))

# ---------------- PIPE MOVEMENT ----------------

def pipemove():
    global pipes, score

    newpipes = []

    for top, bottom, passed in pipes:

        x = top.winfo_x() - 5
        by = bottom.winfo_y()

        if x + top.winfo_width() < 0:
            top.destroy()
            bottom.destroy()

        else:
            top.geometry(f"+{x}+{top.winfo_y()}")
            bottom.geometry(f"+{x}+{by}")

            # score check
            if not passed and x < bird_x:
                score += 1
                score_label.config(text=f"Score: {score}")
                passed = True

            newpipes.append((top, bottom, passed))

    pipes = newpipes

# ---------------- COLLISION ----------------

def collision():

    bx = bird.winfo_x()
    by = bird.winfo_y()
    bx2 = bx + 56
    by2 = by + 40

    for top, bottom, _ in pipes:

        for pipe in (top, bottom):

            px = pipe.winfo_x()
            py = pipe.winfo_y()
            px2 = px + pipe.winfo_width()
            py2 = py + pipe.winfo_height()

            if bx < px2 and bx2 > px and by < py2 and by2 > py:
                gameover()



# ---------------- GAMEOVER ----------------

def gameover():

    global gamerunning
    gamerunning = False

    over = tk.Toplevel()
    over.geometry("300x200+500+300")

    tk.Label(over, text="GAME OVER", font=("Arial", 20)).pack(pady=20)
    tk.Label(over, text=f"Score: {score}", font=("Arial", 15)).pack()

    tk.Button(over, text="Close", command=root.destroy).pack()

# ---------------- BIRD PHYSICS ----------------

def birdfly():

    global bird_speed, bird_y, bird_angle

    bird_speed += 0.7
    bird_y += bird_speed

    bird_angle = max(-25, min(90, bird_speed * 3))

    bird.geometry(f"56x40+{bird_x}+{int(bird_y)}")

def jump(event):
    global bird_speed
    bird_speed = -12

# ---------------- GAME LOOP ----------------
ile = 0
spawn_timer = 0

def loop():

    global ile

    if gamerunning:

        birdfly()
        pipemove()
        collision()
        

        ile += 1

        if ile > 70:
            pipePlacement()
            ile = 0

    root.after(30, loop)

root.mainloop()
