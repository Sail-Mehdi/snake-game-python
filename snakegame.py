import tkinter as tk
import random

WIDTH = 500
HEIGHT = 500
CELL = 25

root = tk.Tk()
root.title("Snake Game - Enhanced by Sail")
root.resizable(False, False)
root.config(bg="#111111")

# ---------- Top Bar ----------
top_frame = tk.Frame(root, bg="#111111")
top_frame.pack(fill="x", padx=10, pady=8)

score_label = tk.Label(top_frame, text="Score: 0", font=("Arial", 13, "bold"), bg="#111111", fg="white")
score_label.pack(side="left")

level_label = tk.Label(top_frame, text="Level: 1", font=("Arial", 13, "bold"), bg="#111111", fg="#00FF88")
level_label.pack(side="left", padx=20)

speed_label = tk.Label(top_frame, text="Speed: Slow", font=("Arial", 13, "bold"), bg="#111111", fg="#FFD700")
speed_label.pack(side="left")

high_label = tk.Label(top_frame, text="Best: 0", font=("Arial", 13, "bold"), bg="#111111", fg="#FF6B6B")
high_label.pack(side="right")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#1A1A1A", highlightthickness=0)
canvas.pack(padx=10, pady=5)

bottom = tk.Label(root, text="Arrow Keys / WASD to Move  |  SPACE = Pause / Start  |  R = Restart",
                  font=("Arial", 10), bg="#111111", fg="#AAAAAA")
bottom.pack(pady=5)

# ---------- Game Variables ----------
snake = [(150, 150), (125, 150), (100, 150)]
direction = "Right"
pending_direction = "Right"  # FIX: prevents instant death on fast key press
food = (300, 300)
score = 0
high_score = 0
level = 1
speed = 180
paused = False
game_over = False
game_started = False

def get_speed_name(s):
    if s >= 170:
        return "Slow"
    elif s >= 130:
        return "Medium"
    elif s >= 90:
        return "Fast"
    else:
        return "Insane"

def draw_grid():
    for i in range(0, WIDTH, CELL):
        canvas.create_line(i, 0, i, HEIGHT, fill="#222222")
        canvas.create_line(0, i, WIDTH, i, fill="#222222")

def draw_snake_and_food():
    draw_grid()
    fx, fy = food
    canvas.create_oval(fx+3, fy+3, fx+CELL-3, fy+CELL-3, fill="#FF2D55", outline="#FF8A9E", width=2)

    for i, (sx, sy) in enumerate(snake):
        if i == 0:
            # Head - clean
            canvas.create_rectangle(sx, sy, sx+CELL, sy+CELL, fill="#00FF88", outline="white", width=1)
            # FIXED EYES - simple 2 white dots with black center
            if direction == "Right":
                canvas.create_oval(sx+14, sy+5, sx+20, sy+11, fill="white")
                canvas.create_oval(sx+14, sy+14, sx+20, sy+20, fill="white")
                canvas.create_oval(sx+16, sy+7, sx+19, sy+10, fill="black")
                canvas.create_oval(sx+16, sy+16, sx+19, sy+19, fill="black")
            elif direction == "Left":
                canvas.create_oval(sx+5, sy+5, sx+11, sy+11, fill="white")
                canvas.create_oval(sx+5, sy+14, sx+11, sy+20, fill="white")
                canvas.create_oval(sx+6, sy+7, sx+9, sy+10, fill="black")
                canvas.create_oval(sx+6, sy+16, sx+9, sy+19, fill="black")
            elif direction == "Up":
                canvas.create_oval(sx+5, sy+5, sx+11, sy+11, fill="white")
                canvas.create_oval(sx+14, sy+5, sx+20, sy+11, fill="white")
                canvas.create_oval(sx+7, sy+7, sx+10, sy+10, fill="black")
                canvas.create_oval(sx+16, sy+7, sx+19, sy+10, fill="black")
            else: # Down
                canvas.create_oval(sx+5, sy+14, sx+11, sy+20, fill="white")
                canvas.create_oval(sx+14, sy+14, sx+20, sy+20, fill="white")
                canvas.create_oval(sx+7, sy+16, sx+10, sy+19, fill="black")
                canvas.create_oval(sx+16, sy+16, sx+19, sy+19, fill="black")
        else:
            color = "#00CC6A" if i % 2 == 0 else "#00AA55"
            canvas.create_rectangle(sx+1, sy+1, sx+CELL-1, sy+CELL-1, fill=color, outline="#1A1A1A")

def draw():
    canvas.delete("all")
    draw_snake_and_food()

def update_labels():
    score_label.config(text=f"Score: {score}")
    level_label.config(text=f"Level: {level}")
    speed_label.config(text=f"Speed: {get_speed_name(speed)}")
    high_label.config(text=f"Best: {high_score}")

def show_start_screen():
    canvas.delete("all")
    draw_grid()
    canvas.create_text(WIDTH//2, HEIGHT//2 - 40, text="SNAKE GAME", fill="#00FF88", font=("Arial", 32, "bold"))
    canvas.create_text(WIDTH//2, HEIGHT//2 + 10, text="Press SPACE to Start", fill="white", font=("Arial", 14))
    canvas.create_text(WIDTH//2, HEIGHT//2 + 50, text="Eat red food - Don't hit wall or yourself", fill="#AAAAAA", font=("Arial", 11))
    canvas.create_text(WIDTH//2, HEIGHT//2 + 80, text="Speed increases every 30 points!", fill="#FFD700", font=("Arial", 11, "bold"))

def show_game_over():
    # FIX: Draw semi-transparent background first, then box on TOP so snake doesn't cut through
    canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#000000", stipple="gray50")
    canvas.create_rectangle(60, 170, WIDTH-60, 330, fill="#222222", outline="#FF2D55", width=2)
    canvas.create_text(WIDTH//2, 210, text="GAME OVER", fill="#FF2D55", font=("Arial", 26, "bold"))
    canvas.create_text(WIDTH//2, 250, text=f"Score: {score}  |  Level: {level}", fill="white", font=("Arial", 14))
    canvas.create_text(WIDTH//2, 275, text=f"Best Score: {high_score}", fill="#FFD700", font=("Arial", 13, "bold"))
    canvas.create_text(WIDTH//2, 305, text="Press R to Play Again", fill="#00FF88", font=("Arial", 12))

def move():
    global food, score, high_score, level, speed, game_over, direction, pending_direction

    if paused or game_over or not game_started:
        return

    # Use pending direction - this fixes the fast double-key bug
    direction = pending_direction

    head_x, head_y = snake[0]
    if direction == "Right":
        head_x += CELL
    elif direction == "Left":
        head_x -= CELL
    elif direction == "Up":
        head_y -= CELL
    elif direction == "Down":
        head_y += CELL

    new_head = (head_x, head_y)

    if (head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or new_head in snake):
        game_over = True
        if score > high_score:
            high_score = score
        update_labels()
        draw()
        show_game_over()
        return

    snake.insert(0, new_head)

    if new_head == food:
        score += 10
        if score > high_score:
            high_score = score
        new_level = score // 30 + 1
        if new_level != level:
            level = new_level
            speed = max(60, 180 - (level - 1) * 15)
        update_labels()
        while True:
            fx = random.randrange(0, WIDTH, CELL)
            fy = random.randrange(0, HEIGHT, CELL)
            if (fx, fy) not in snake:
                food = (fx, fy)
                break
    else:
        snake.pop()

    draw()
    root.after(speed, move)

def reset_game():
    global snake, direction, pending_direction, food, score, level, speed, paused, game_over, game_started
    snake = [(150, 150), (125, 150), (100, 150)]
    direction = "Right"
    pending_direction = "Right"
    food = (300, 300)
    score = 0
    level = 1
    speed = 180
    paused = False
    game_over = False
    game_started = True
    update_labels()
    draw()
    move()

def change_dir(new_dir):
    global pending_direction
    opposite = {"Right": "Left", "Left": "Right", "Up": "Down", "Down": "Up"}
    # Check against pending, not current - prevents 180 turn bug
    if new_dir != opposite[pending_direction] and new_dir != pending_direction:
        pending_direction = new_dir

def on_key(event):
    global paused, game_started
    key = event.keysym
    if key in ["Right", "Left", "Up", "Down"]:
        if game_started and not game_over:
            change_dir(key)
    elif key.lower() in ["d", "a", "w", "s"]:
        if game_started and not game_over:
            m = {"d": "Right", "a": "Left", "w": "Up", "s": "Down"}
            change_dir(m[key.lower()])
    elif key == "space":
        if not game_started or game_over:
            reset_game()
        else:
            paused = not paused
            if not paused:
                move()
            else:
                canvas.create_text(WIDTH//2, HEIGHT//2, text="PAUSED", fill="white", font=("Arial", 24, "bold"))
    elif key.lower() == "r":
        reset_game()

root.bind("<Key>", on_key)
canvas.bind("<Button-1>", lambda e: reset_game() if not game_started or game_over else None)

update_labels()
show_start_screen()
root.mainloop()