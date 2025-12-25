import tkinter as tk
from tkinter import messagebox, font

def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != "":
            return row[0], [(board.index(row), i) for i in range(3)]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != "":
            return board[0][col], [(i, col) for i in range(3)]
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
        return board[0][0], [(i, i) for i in range(3)]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
        return board[0][2], [(0,2),(1,1),(2,0)]
    return None, []

def is_board_full(board):
    return all(cell != "" for row in board for cell in row)

def minimax(board, depth, is_maximizing):
    win, _ = check_winner(board)
    if win == "O":
        return 1
    elif win == "X":
        return -1
    elif is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = "O"
                    score = minimax(board, depth + 1, False)
                    board[r][c] = ""
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = "X"
                    score = minimax(board, depth + 1, True)
                    board[r][c] = ""
                    best_score = min(score, best_score)
        return best_score

def computer_move(board, buttons):
    best_score = -float("inf")
    move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == "":
                board[r][c] = "O"
                score = minimax(board, 0, False)
                board[r][c] = ""
                if score > best_score:
                    best_score = score
                    move = (r, c)
    if move:
        board[move[0]][move[1]] = "O"
        buttons[move[0]][move[1]].config(text="O", state="disabled", fg="#1976D2", bg="#E3F2FD")

class TicTacToeUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe Pro Edition")
        self.root.configure(bg="#1a1a2e")
        self.root.iconbitmap('')  # You can set a custom icon path here if you have one
        self.custom_font = font.Font(family="Segoe UI", size=22, weight="bold")
        self.score_font = font.Font(family="Segoe UI", size=14, weight="bold")
        self.logo_font = font.Font(family="Segoe UI", size=32, weight="bold")
        self.status_font = font.Font(family="Segoe UI", size=13, weight="normal")
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.mode = tk.StringVar(value="2")
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.status_var = tk.StringVar(value="Welcome to Tic-Tac-Toe Pro Edition!")
        self.create_title_screen()

    def create_title_screen(self):
        self.clear_root()
        frame = tk.Frame(self.root, bg="#1a1a2e")
        frame.pack(expand=True)
        logo = tk.Label(frame, text="Tic-Tac-Toe", font=self.logo_font, fg="#FFD600", bg="#1a1a2e")
        logo.pack(pady=(40,10))
        subtitle = tk.Label(frame, text="Pro Edition", font=("Segoe UI", 18, "italic"), fg="#B0BEC5", bg="#1a1a2e")
        subtitle.pack(pady=(0,30))
        start_btn = tk.Button(frame, text="Start Game", font=self.custom_font, bg="#43A047", fg="white",
                              activebackground="#388E3C", activeforeground="white", width=12, height=1,
                              command=self.create_main_ui, bd=0, relief="ridge", cursor="hand2", highlightthickness=0)
        start_btn.pack(pady=10)
        quit_btn = tk.Button(frame, text="Quit", font=self.custom_font, bg="#D32F2F", fg="white",
                             activebackground="#B71C1C", activeforeground="white", width=12, height=1,
                             command=self.root.quit, bd=0, relief="ridge", cursor="hand2", highlightthickness=0)
        quit_btn.pack(pady=10)
        credits = tk.Label(frame, text="© 2024 Omar AbdElpaq", font=("Segoe UI", 10), fg="#B0BEC5", bg="#1a1a2e")
        credits.pack(side="bottom", pady=10)

    def create_main_ui(self):
        self.clear_root()
        top_frame = tk.Frame(self.root, bg="#1a1a2e")
        top_frame.pack(pady=10)
        tk.Label(top_frame, text="Mode:", bg="#1a1a2e", fg="#FFD600", font=self.score_font).pack(side="left")
        tk.Radiobutton(top_frame, text="Vs Friend", variable=self.mode, value="1", bg="#1a1a2e", fg="#B0BEC5",
                       selectcolor="#FFD600", font=self.score_font, activebackground="#1a1a2e").pack(side="left")
        tk.Radiobutton(top_frame, text="Vs Computer", variable=self.mode, value="2", bg="#1a1a2e", fg="#B0BEC5",
                       selectcolor="#FFD600", font=self.score_font, activebackground="#1a1a2e").pack(side="left")
        reset_btn = tk.Button(top_frame, text="Reset", command=self.reset_board, bg="#1976D2", fg="white",
                              font=self.score_font, bd=0, relief="ridge", cursor="hand2", highlightthickness=0)
        reset_btn.pack(side="left", padx=10)
        menu_btn = tk.Button(top_frame, text="Menu", command=self.create_title_screen, bg="#616161", fg="white",
                             font=self.score_font, bd=0, relief="ridge", cursor="hand2", highlightthickness=0)
        menu_btn.pack(side="left", padx=10)

        self.score_label = tk.Label(self.root, text=self.get_score_text(), font=self.score_font,
                                    bg="#1a1a2e", fg="#FFD600")
        self.score_label.pack(pady=5)

        board_frame = tk.Frame(self.root, bg="#1a1a2e")
        board_frame.pack()
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame, text="", width=5, height=2, font=self.custom_font,
                    bg="#23234b", fg="#FFD600", activebackground="#39396b", activeforeground="#FFD600",
                    command=lambda r=r, c=c: self.on_click(r, c), bd=0, relief="ridge", cursor="hand2",
                    highlightthickness=0
                )
                btn.grid(row=r, column=c, padx=8, pady=8)
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#39396b"))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#23234b"))
                self.buttons[r][c] = btn

        status_bar = tk.Label(self.root, textvariable=self.status_var, font=self.status_font,
                              bg="#23234b", fg="#FFD600", anchor="w", bd=0, relief="flat", padx=10)
        status_bar.pack(fill="x", pady=(10,0))

        credits = tk.Label(self.root, text="© 2024 Omar AbdElpaq", font=("Segoe UI", 10), fg="#B0BEC5", bg="#1a1a2e")
        credits.pack(side="bottom", pady=10)

    def get_score_text(self):
        return f"X: {self.scores['X']}   O: {self.scores['O']}   Draws: {self.scores['Draw']}"

    def on_click(self, r, c):
        if self.board[r][c] == "" and not check_winner(self.board)[0]:
            self.board[r][c] = self.current_player
            color = "#FFD600" if self.current_player == "X" else "#00B8D4"
            bg_color = "#23234b"
            self.buttons[r][c].config(text=self.current_player, state="disabled", fg=color, bg=bg_color)
            self.status_var.set(f"Player {self.current_player} moved.")
            winner, win_cells = check_winner(self.board)
            if winner:
                self.scores[winner] += 1
                self.animate_win(win_cells)
                self.score_label.config(text=self.get_score_text())
                self.status_var.set(f"Player {winner} wins!")
                self.root.after(800, lambda: self.show_end_dialog(f"Player {winner} wins!"))
                return
            elif is_board_full(self.board):
                self.scores["Draw"] += 1
                self.score_label.config(text=self.get_score_text())
                self.status_var.set("It's a draw!")
                self.root.after(400, lambda: self.show_end_dialog("It's a draw!"))
                return
            if self.mode.get() == "1":
                self.current_player = "O" if self.current_player == "X" else "X"
                self.status_var.set(f"Player {self.current_player}'s turn.")
            else:
                if self.current_player == "X":
                    self.current_player = "O"
                    self.status_var.set("Computer is thinking...")
                    self.root.after(400, self.computer_turn)

    def computer_turn(self):
        computer_move(self.board, self.buttons)
        winner, win_cells = check_winner(self.board)
        if winner:
            self.scores[winner] += 1
            self.animate_win(win_cells)
            self.score_label.config(text=self.get_score_text())
            self.status_var.set(f"Player {winner} wins!")
            self.root.after(800, lambda: self.show_end_dialog(f"Player {winner} wins!"))
        elif is_board_full(self.board):
            self.scores["Draw"] += 1
            self.score_label.config(text=self.get_score_text())
            self.status_var.set("It's a draw!")
            self.root.after(400, lambda: self.show_end_dialog("It's a draw!"))
        else:
            self.current_player = "X"
            self.status_var.set("Player X's turn.")

    def animate_win(self, win_cells):
        for r, c in win_cells:
            self.buttons[r][c].config(bg="#FFD600", fg="#23272F")
        self.disable_all()

    def disable_all(self):
        for row in self.buttons:
            for btn in row:
                btn.config(state="disabled")

    def reset_board(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", state="normal", fg="#FFD600", bg="#23234b")
        self.status_var.set("Board reset. Player X's turn.")

    def show_end_dialog(self, msg):
        if messagebox.askyesno("Game Over", f"{msg}\n\nPlay again?"):
            self.reset_board()
        else:
            self.create_title_screen()

    def clear_root(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("420x560")
    app = TicTacToeUI(root)
    root.mainloop()
