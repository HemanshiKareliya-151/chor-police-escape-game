
import tkinter as tk
import random

# ---------------- GAME SETTINGS ----------------

WIDTH = 670
HEIGHT = 600

ROAD_LEFT = 130
ROAD_RIGHT = 540

PLAYER_Y = 510

score = 0
speed = 6
game_running = False
police_list = []
frame_count = 0

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("CHOR POLICE ESCAPE")
root.geometry("670x760")
root.resizable(False, False)
root.configure(bg="#111827")

title = tk.Label(
    root,
    text="CHOR POLICE ESCAPE",
    font=("Arial", 28, "bold"),
    bg="#111827",
    fg="white"
)
title.pack(pady=(10, 5))

score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 22, "bold"),
    bg="#111827",
    fg="#22c55e"
)
score_label.pack(pady=(0, 10))

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#15803d",
    highlightthickness=0
)
canvas.pack()

# ---------------- ROAD ----------------

canvas.create_rectangle(
    ROAD_LEFT, 0,
    ROAD_RIGHT, HEIGHT,
    fill="#374151",
    outline="white",
    width=5
)

road_lines = []

for y in range(-100, HEIGHT, 160):
    line = canvas.create_rectangle(
        335, y,
        345, y + 70,
        fill="white",
        outline=""
    )
    road_lines.append(line)

# ---------------- DRAW CHOR ----------------

def draw_chor(x, y):

    tag = "player"

    # Head
    canvas.create_oval(
        x - 20, y - 35,
        x + 20, y + 5,
        fill="#f5c18b",
        outline="black",
        width=2,
        tags=tag
    )

    # Black mask
    canvas.create_rectangle(
        x - 20, y - 22,
        x + 20, y - 10,
        fill="black",
        outline="",
        tags=tag
    )

    # Eyes
    canvas.create_oval(
        x - 12, y - 20,
        x - 7, y - 15,
        fill="white",
        tags=tag
    )

    canvas.create_oval(
        x + 7, y - 20,
        x + 12, y - 15,
        fill="white",
        tags=tag
    )

    # Body
    canvas.create_rectangle(
        x - 22, y + 5,
        x + 22, y + 42,
        fill="#222222",
        outline="white",
        width=2,
        tags=tag
    )

    # White stripes
    for sy in [y + 15, y + 27, y + 39]:
        canvas.create_line(
            x - 18, sy,
            x + 18, sy,
            fill="white",
            width=3,
            tags=tag
        )

    # Hands
    canvas.create_line(
        x - 20, y + 10,
        x - 32, y + 32,
        fill="#f5c18b",
        width=7,
        tags=tag
    )

    canvas.create_line(
        x + 20, y + 10,
        x + 32, y + 32,
        fill="#f5c18b",
        width=7,
        tags=tag
    )

    # Legs
    canvas.create_line(
        x - 10, y + 42,
        x - 10, y + 58,
        fill="black",
        width=9,
        tags=tag
    )

    canvas.create_line(
        x + 10, y + 42,
        x + 10, y + 58,
        fill="black",
        width=9,
        tags=tag
    )

    # Shoes
    canvas.create_oval(
        x - 28, y + 52,
        x - 3, y + 65,
        fill="black",
        tags=tag
    )

    canvas.create_oval(
        x + 3, y + 52,
        x + 28, y + 65,
        fill="black",
        tags=tag
    )


# ---------------- DRAW POLICE ----------------

def draw_police(x, y, tag):

    # Face
    canvas.create_oval(
        x - 19, y - 28,
        x + 19, y + 10,
        fill="#f5c18b",
        outline="black",
        width=2,
        tags=tag
    )

    # Eyes
    canvas.create_oval(
        x - 11, y - 13,
        x - 6, y - 8,
        fill="black",
        tags=tag
    )

    canvas.create_oval(
        x + 6, y - 13,
        x + 11, y - 8,
        fill="black",
        tags=tag
    )

    # Police cap
    canvas.create_rectangle(
        x - 24, y - 35,
        x + 24, y - 25,
        fill="#1d4ed8",
        outline="white",
        width=2,
        tags=tag
    )

    canvas.create_rectangle(
        x - 15, y - 44,
        x + 15, y - 35,
        fill="#1d4ed8",
        outline="white",
        tags=tag
    )

    # Cap badge
    canvas.create_oval(
        x - 5, y - 42,
        x + 5, y - 32,
        fill="yellow",
        outline="black",
        tags=tag
    )

    # Body
    canvas.create_rectangle(
        x - 22, y + 10,
        x + 22, y + 48,
        fill="#2563eb",
        outline="white",
        width=2,
        tags=tag
    )

    # Badge
    canvas.create_oval(
        x + 4, y + 18,
        x + 15, y + 29,
        fill="yellow",
        outline="white",
        tags=tag
    )

    # Belt
    canvas.create_line(
        x - 20, y + 37,
        x + 20, y + 37,
        fill="black",
        width=5,
        tags=tag
    )

    # Hands
    canvas.create_line(
        x - 20, y + 15,
        x - 31, y + 39,
        fill="#f5c18b",
        width=7,
        tags=tag
    )

    canvas.create_line(
        x + 20, y + 15,
        x + 31, y + 39,
        fill="#f5c18b",
        width=7,
        tags=tag
    )

    # Legs
    canvas.create_line(
        x - 10, y + 48,
        x - 10, y + 61,
        fill="black",
        width=8,
        tags=tag
    )

    canvas.create_line(
        x + 10, y + 48,
        x + 10, y + 61,
        fill="black",
        width=8,
        tags=tag
    )

    # Shoes
    canvas.create_oval(
        x - 25, y + 57,
        x - 2, y + 68,
        fill="black",
        tags=tag
    )

    canvas.create_oval(
        x + 2, y + 57,
        x + 25, y + 68,
        fill="black",
        tags=tag
    )


# ---------------- PLAYER ----------------

player_x = 335

draw_chor(player_x, PLAYER_Y)


# ---------------- POLICE SPAWNING ----------------

def spawn_police():

    x = random.choice([175, 335, 495])

    tag = "police_" + str(random.randint(100000, 999999))

    draw_police(x, -50, tag)

    police_list.append({
        "x": x,
        "y": -50,
        "tag": tag
    })


# ---------------- PLAYER MOVEMENT ----------------

def move_left(event):

    global player_x

    if game_running and player_x > ROAD_LEFT + 45:

        canvas.move("player", -80, 0)
        player_x -= 80


def move_right(event):

    global player_x

    if game_running and player_x < ROAD_RIGHT - 45:

        canvas.move("player", 80, 0)
        player_x += 80


root.bind("<Left>", move_left)
root.bind("<Right>", move_right)


# ---------------- COLLISION ----------------

def check_collision(police):

    px1 = player_x - 28
    px2 = player_x + 28

    py1 = PLAYER_Y - 35
    py2 = PLAYER_Y + 65

    ex1 = police["x"] - 32
    ex2 = police["x"] + 32

    ey1 = police["y"] - 35
    ey2 = police["y"] + 68

    if px1 < ex2 and px2 > ex1 and py1 < ey2 and py2 > ey1:
        return True

    return False


# ---------------- GAME OVER ----------------

def game_over():

    global game_running

    game_running = False

    canvas.create_rectangle(
        85, 205,
        585, 510,
        fill="#111827",
        outline="white",
        width=3,
        tags="gameover"
    )

    canvas.create_text(
        WIDTH // 2, 260,
        text="POLICE CAUGHT YOU!",
        font=("Arial", 29, "bold"),
        fill="#ef4444",
        tags="gameover"
    )

    canvas.create_text(
        WIDTH // 2, 315,
        text=f"Your Score: {score}",
        font=("Arial", 25, "bold"),
        fill="white",
        tags="gameover"
    )

    # Button is placed below the score
    canvas.itemconfigure(restart_window, state="normal")


# ---------------- RESTART ----------------

def restart_game():

    global score, speed, player_x
    global game_running, police_list, frame_count

    score = 0
    speed = 6
    player_x = 335
    frame_count = 0
    police_list = []

    canvas.delete("all")

    # Draw road again
    canvas.configure(bg="#15803d")

    canvas.create_rectangle(
        ROAD_LEFT, 0,
        ROAD_RIGHT, HEIGHT,
        fill="#374151",
        outline="white",
        width=5
    )

    road_lines.clear()

    for y in range(-100, HEIGHT, 160):
        line = canvas.create_rectangle(
            335, y,
            345, y + 70,
            fill="white",
            outline=""
        )
        road_lines.append(line)

    # Draw player
    draw_chor(player_x, PLAYER_Y)

    # Recreate game over box
    canvas.create_rectangle(
        85, 205,
        585, 510,
        fill="#111827",
        outline="white",
        width=3,
        tags="gameover"
    )

    canvas.create_text(
        WIDTH // 2, 260,
        text="POLICE CAUGHT YOU!",
        font=("Arial", 29, "bold"),
        fill="#ef4444",
        tags="gameover"
    )

    canvas.create_text(
        WIDTH // 2, 315,
        text=f"Your Score: {score}",
        font=("Arial", 25, "bold"),
        fill="white",
        tags="gameover"
    )

    # Hide old overlay and button
    canvas.delete("gameover")
    canvas.itemconfigure(restart_window, state="hidden")

    score_label.config(text="Score: 0")

    game_running = True

    update_game()


# ---------------- RESTART BUTTON ----------------

restart_button = tk.Button(
    canvas,
    text="RESTART GAME",
    font=("Arial", 16, "bold"),
    bg="#22c55e",
    fg="white",
    activebackground="#16a34a",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=25,
    pady=12,
    cursor="hand2",
    command=restart_game
)

restart_window = canvas.create_window(
    WIDTH // 2,
    445,
    window=restart_button,
    width=240,
    height=60
)

canvas.itemconfigure(restart_window, state="hidden")


# ---------------- GAME LOOP ----------------

def update_game():

    global score, speed, game_running, frame_count

    if not game_running:
        return

    frame_count += 1

    # Move road lines
    for line in road_lines:

        canvas.move(line, 0, speed)

        coords = canvas.coords(line)

        if coords[1] > HEIGHT:
            canvas.move(line, 0, -HEIGHT - 160)

    # Spawn police
    if frame_count % 45 == 0 and len(police_list) < 4:
        spawn_police()

    # Move police
    for police in police_list[:]:

        canvas.move(police["tag"], 0, speed)

        police["y"] += speed

        # Check collision
        if check_collision(police):
            game_over()
            return

        # Police passed the player
        if police["y"] > HEIGHT + 70:

            canvas.delete(police["tag"])
            police_list.remove(police)

            score += 1

            score_label.config(text=f"Score: {score}")

            # Increase speed every 10 points
            speed = 6 + (score // 10) * 2

    root.after(30, update_game)


# ---------------- START GAME ----------------

game_running = True

root.after(500, update_game)

root.mainloop()