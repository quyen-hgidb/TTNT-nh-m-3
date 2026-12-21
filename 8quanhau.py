import tkinter as tk
import random

N = 8
queens = [-1] * N
solutions = []


def is_safe(row, col, cols, diag1, diag2):
    return col not in cols and (row - col) not in diag1 and (row + col) not in diag2


def solve(row, cols, diag1, diag2):
    if row == N:
        solutions.append(queens[:])
        return

    for col in range(N):
        if is_safe(row, col, cols, diag1, diag2):
            queens[row] = col
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            solve(row + 1, cols, diag1, diag2)

            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            queens[row] = -1


solve(0, set(), set(), set())

#  GIAO DIỆN

BG = "#1e1f29"
PANEL = "#282a36"
ACCENT = "#bd93f9"
ACCENT_HOVER = "#d0b0ff"
TEXT = "#f8f8f2"
MUTED = "#8b8fa8"
LIGHT_CELL = "#f0d9b5"
DARK_CELL = "#b58863"
HIGHLIGHT = "#ffd166"
LINE_COLOR = "#e5484d"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SUB = ("Segoe UI", 10)
FONT_BTN = ("Segoe UI", 10, "bold")

root = tk.Tk()
root.title("♛ 8 Queens Visualization")
root.configure(bg=BG)
root.geometry("720x860")
root.minsize(560, 720)          # cho phép thu nhỏ/phóng to tự do

index = 0
auto_job = None
show_lines = tk.BooleanVar(value=True)
show_hint = tk.BooleanVar(value=True)

CELL = 70
X0 = 0
Y0 = 0


def compute_layout():
    """Tính kích thước ô cờ và vị trí bàn cờ theo kích thước canvas hiện tại."""
    global CELL, X0, Y0
    w = max(canvas.winfo_width(), 100)
    h = max(canvas.winfo_height(), 100)
    pad = max(26, int(min(w, h) * 0.06))       # chừa chỗ cho toạ độ
    CELL = max(20, (min(w, h) - 2 * pad) // N)
    board = CELL * N
    X0 = (w - board) // 2
    Y0 = (h - board) // 2


def cell_center(r, c):
    return X0 + c * CELL + CELL / 2, Y0 + r * CELL + CELL / 2


header = tk.Frame(root, bg=BG)
header.pack(side="top", fill="x", padx=24, pady=(16, 4))
tk.Label(header, text="♛  Bài toán 8 quân hậu", font=FONT_TITLE,
         bg=BG, fg=TEXT).pack(anchor="w")
tk.Label(header,
         text=f"Tìm được tất cả {len(solutions)} nghiệm bằng thuật toán quay lui",
         font=FONT_SUB, bg=BG, fg=MUTED).pack(anchor="w")

extra = tk.Frame(root, bg=BG)
extra.pack(side="bottom", pady=(2, 14))
options = tk.Frame(root, bg=BG)
options.pack(side="bottom", pady=(4, 2))
controls = tk.Frame(root, bg=BG)
controls.pack(side="bottom", pady=(10, 2))
info = tk.Frame(root, bg=BG)
info.pack(side="bottom", fill="x", padx=24)

board_frame = tk.Frame(root, bg=PANEL, highlightbackground="#3a3d4f",
                       highlightthickness=1)
board_frame.pack(side="top", fill="both", expand=True, padx=24, pady=10)

canvas = tk.Canvas(board_frame, width=520, height=520, bg=PANEL,
                   highlightthickness=0)
canvas.pack(fill="both", expand=True, padx=6, pady=6)


def draw_attack_lines(solution):
    lw = max(1, CELL // 40)
    dash = (4, 4)
    for r in range(N):
        c = solution[r]
        cx, cy = cell_center(r, c)

        canvas.create_line(X0 + 6, cy, X0 + CELL * N - 6, cy,
                           fill=LINE_COLOR, width=lw, dash=dash)
        canvas.create_line(cx, Y0 + 6, cx, Y0 + CELL * N - 6,
                           fill=LINE_COLOR, width=lw, dash=dash)

        k1, k2 = min(r, c), min(N - 1 - r, N - 1 - c)
        x1, y1 = cell_center(r - k1, c - k1)
        x2, y2 = cell_center(r + k2, c + k2)
        canvas.create_line(x1, y1, x2, y2, fill=LINE_COLOR, width=lw, dash=dash)

        k1, k2 = min(r, N - 1 - c), min(N - 1 - r, c)
        x1, y1 = cell_center(r - k1, c + k1)
        x2, y2 = cell_center(r + k2, c - k2)
        canvas.create_line(x1, y1, x2, y2, fill=LINE_COLOR, width=lw, dash=dash)


def draw_board(solution):
    compute_layout()
    canvas.delete("all")
    board = CELL * N
    shadow = max(3, CELL // 16)
    border = max(3, CELL // 20)


    canvas.create_rectangle(X0 + shadow, Y0 + shadow,
                            X0 + board + shadow, Y0 + board + shadow,
                            fill="#14151c", outline="")
    canvas.create_rectangle(X0 - border, Y0 - border,
                            X0 + board + border, Y0 + board + border,
                            fill="#5a3d2b", outline="")


    for r in range(N):
        for c in range(N):
            color = LIGHT_CELL if (r + c) % 2 == 0 else DARK_CELL
            canvas.create_rectangle(
                X0 + c * CELL, Y0 + r * CELL,
                X0 + (c + 1) * CELL, Y0 + (r + 1) * CELL,
                fill=color, outline=""
            )

    coord_font = ("Segoe UI", max(8, int(CELL * 0.16)), "bold")
    gap = max(14, int(CELL * 0.28))
    for i in range(N):
        canvas.create_text(X0 + i * CELL + CELL / 2, Y0 + board + gap,
                           text=str(i + 1), font=coord_font, fill=MUTED)
        canvas.create_text(X0 - gap, Y0 + i * CELL + CELL / 2,
                           text=str(i + 1), font=coord_font, fill=MUTED)

    if show_lines.get():
        draw_attack_lines(solution)


    queen_font = ("Segoe UI Symbol", max(14, int(CELL * 0.55)))
    rad = CELL * 0.39
    off = max(1, CELL / 45)
    for r in range(N):
        c = solution[r]
        cx, cy = cell_center(r, c)
        canvas.create_oval(cx - rad, cy - rad, cx + rad, cy + rad,
                           fill=HIGHLIGHT, outline="#c9962b",
                           width=max(1, CELL // 35))
        canvas.create_text(cx + off, cy + off * 1.6, text="♛",
                           font=queen_font, fill="#7a5a10")
        canvas.create_text(cx, cy, text="♛", font=queen_font, fill="#1b1b1b")


def draw_progress(event=None):
    progress.delete("all")
    w = progress.winfo_width()
    progress.create_rectangle(0, 0, w, 6, fill="#3a3d4f", outline="")
    progress.create_rectangle(0, 0, w * (index + 1) / len(solutions), 6,
                              fill=ACCENT, outline="")


def update_status():
    sol = solutions[index]
    counter_var.set(f"Nghiệm  {index + 1} / {len(solutions)}")
    if show_hint.get():
        pos = "  ".join(f"({r + 1},{c + 1})" for r, c in enumerate(sol))
        detail_var.set(f"Vị trí (hàng, cột):  {pos}")
    else:
        detail_var.set("")
    draw_progress()


def refresh():
    draw_board(solutions[index])
    update_status()



def show_next():
    global index
    index = (index + 1) % len(solutions)
    refresh()


def show_prev():
    global index
    index = (index - 1) % len(solutions)
    refresh()


def show_random():
    global index
    if len(solutions) > 1:
        new = index
        while new == index:
            new = random.randrange(len(solutions))
        index = new
    refresh()


def go_to(event=None):
    global index
    try:
        n = int(goto_entry.get())
    except ValueError:
        return
    if 1 <= n <= len(solutions):
        index = n - 1
        refresh()
    goto_entry.delete(0, "end")


def auto_step():
    global auto_job
    show_next()
    auto_job = root.after(speed.get(), auto_step)


def toggle_auto():
    global auto_job
    if auto_job is None:
        auto_btn.config(text="⏸  Dừng")
        auto_job = root.after(speed.get(), auto_step)
    else:
        root.after_cancel(auto_job)
        auto_job = None
        auto_btn.config(text="▶  Tự động")


def toggle_fullscreen(event=None):
    root.attributes("-fullscreen", not root.attributes("-fullscreen"))


def exit_fullscreen(event=None):
    root.attributes("-fullscreen", False)



def make_button(parent, text, command, primary=False):
    bg = ACCENT if primary else "#3a3d4f"
    fg = "#1e1f29" if primary else TEXT
    hover = ACCENT_HOVER if primary else "#4a4e65"
    b = tk.Button(parent, text=text, command=command, font=FONT_BTN,
                  bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
                  relief="flat", bd=0, padx=14, pady=8, cursor="hand2")
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b


counter_var = tk.StringVar()
detail_var = tk.StringVar()

tk.Label(info, textvariable=counter_var, font=("Segoe UI", 14, "bold"),
         bg=BG, fg=ACCENT).pack(anchor="w")
progress = tk.Canvas(info, height=6, bg=BG, highlightthickness=0)
progress.pack(fill="x", pady=(4, 6))
progress.bind("<Configure>", draw_progress)

detail_label = tk.Label(info, textvariable=detail_var, font=("Consolas", 9),
                        bg=BG, fg=MUTED, justify="left", anchor="w")
detail_label.pack(fill="x")
info.bind("<Configure>", lambda e: detail_label.config(wraplength=e.width))

make_button(controls, "◀  Trước", show_prev).grid(row=0, column=0, padx=4)
make_button(controls, "Tiếp  ▶", show_next, primary=True).grid(row=0, column=1, padx=4)
make_button(controls, "🎲  Ngẫu nhiên", show_random).grid(row=0, column=2, padx=4)
auto_btn = make_button(controls, "▶  Tự động", toggle_auto)
auto_btn.grid(row=0, column=3, padx=4)

for text, var in (("Hiện đường tấn công", show_lines),
                  ("Hiện toạ độ", show_hint)):
    tk.Checkbutton(options, text=text, variable=var, command=refresh,
                   bg=BG, fg=TEXT, selectcolor=PANEL, activebackground=BG,
                   activeforeground=TEXT, font=FONT_SUB,
                   cursor="hand2").pack(side="left", padx=10)

tk.Label(extra, text="Tốc độ (ms):", bg=BG, fg=MUTED, font=FONT_SUB).pack(side="left")
speed = tk.Scale(extra, from_=100, to=1500, orient="horizontal", length=120,
                 showvalue=True, bg=BG, fg=TEXT, troughcolor=PANEL,
                 highlightthickness=0, bd=0, activebackground=ACCENT)
speed.set(500)
speed.pack(side="left", padx=(4, 18))

tk.Label(extra, text="Đi tới nghiệm:", bg=BG, fg=MUTED, font=FONT_SUB).pack(side="left")
goto_entry = tk.Entry(extra, width=5, justify="center", bg=PANEL, fg=TEXT,
                      insertbackground=TEXT, relief="flat", font=FONT_SUB)
goto_entry.pack(side="left", padx=6, ipady=4)
goto_entry.bind("<Return>", go_to)
make_button(extra, "Đi", go_to).pack(side="left")


root.bind("<Right>", lambda e: show_next())
root.bind("<Left>", lambda e: show_prev())
root.bind("<space>", lambda e: toggle_auto() if root.focus_get() is not goto_entry else None)
root.bind("r", lambda e: show_random() if root.focus_get() is not goto_entry else None)
root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", exit_fullscreen)


canvas.bind("<Configure>", lambda e: refresh())

root.mainloop()