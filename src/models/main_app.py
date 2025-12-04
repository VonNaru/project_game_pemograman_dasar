import tkinter as tk
from tkinter import filedialog, messagebox
import os
from game_logic import Connect4Model

# Poin 11: Class & OOP
class Connect4GUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Connect 4 Game")
        self.master.geometry("750x700")
        self.current_bg = "white"
        self.current_fg = "black"
        
        # Poin 11: Object
        self.model = Connect4Model()
        self.create_ui()
        self.draw_board()
    
    def create_ui(self):
        """Create UI - Poin 14: Tkinter"""
        # Menu Bar
        self.create_menu_bar()
        
        # Buttons
        frame = tk.Frame(self.master, bg=self.current_bg)
        frame.pack(pady=10)
        
        tk.Button(frame, text="New Game", command=self.new_game).pack(side=tk.LEFT, padx=5)
        
        # Tombol control
        control_frame = tk.Frame(self.master)
        control_frame.pack(pady=10)

        save_btn = tk.Button(control_frame, text="Save", command=self.save_game)
        save_btn.pack(side=tk.LEFT, padx=5)

        load_btn = tk.Button(control_frame, text="Load", command=self.load_game)
        load_btn.pack(side=tk.LEFT, padx=5)

        # Tambahkan tombol background
        black_bg_btn = tk.Button(control_frame, text="🌙 Hitam", command=self.set_black_bg, bg="gray20", fg="white")
        black_bg_btn.pack(side=tk.LEFT, padx=5)

        white_bg_btn = tk.Button(control_frame, text="☀️ Putih", command=self.set_white_bg, bg="white", fg="black")
        white_bg_btn.pack(side=tk.LEFT, padx=5)
        
        # Status
        self.status = tk.Label(self.master, text="Player 1's turn (Red)", font=("Arial", 14), bg=self.current_bg, fg=self.current_fg)
        self.status.pack(pady=5)
        
        # Canvas
        self.canvas = tk.Canvas(self.master, width=700, height=600, bg='blue')
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.click)
    
    def create_menu_bar(self):
        """Buat menu bar dengan opsi background"""
        menubar = tk.Menu(self.master)
        self.master.config(menu=menubar)
        
        # Menu Settings
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Settings", menu=settings_menu)
        settings_menu.add_command(label="Background Hitam", command=self.set_black_bg)
        settings_menu.add_command(label="Background Putih", command=self.set_white_bg)
        settings_menu.add_separator()
        settings_menu.add_command(label="Exit", command=self.master.quit)
    
    def draw_board(self):
        """Draw board - Poin 7: Nested loop"""
        self.canvas.delete("all")
        
        # Poin 7: Nested loop untuk drawing
        for row in range(self.model.rows):
            for col in range(self.model.cols):
                x = col * 100 + 50
                y = row * 100 + 50
                
                # Poin 4: Pengkondisian
                if self.model.board[row][col] == 1:
                    color = 'red'
                elif self.model.board[row][col] == 2:
                    color = 'yellow'
                else:
                    color = 'white'
                    
                self.canvas.create_oval(x-30, y-30, x+30, y+30, fill=color, outline='black')
        
        self.update_status()
    
    def click(self, event):
        """Handle click - Poin 6: Fungsi"""
        # Poin 4: Pengkondisian
        if self.model.winner:
            return
            
        # Poin 3: Operator aritmatika
        col = event.x // 100
        
        if self.model.make_move(col):
            self.draw_board()
            
            # Poin 4: Pengkondisian
            if self.model.winner:
                winner = "Player 1 (Red)" if self.model.winner == 1 else "Player 2 (Yellow)"
                messagebox.showinfo("Game Over", f"{winner} wins!")
        else:
            messagebox.showwarning("Invalid", "Column full!")
    
    def update_status(self):
        """Update status - Poin 6: Fungsi"""
        # Poin 4: Pengkondisian & Poin 2: String formatting
        if self.model.winner:
            text = f"Game Over - Player {self.model.winner} wins!"
        else:
            player = "Player 1 (Red)" if self.model.current_turn == 1 else "Player 2 (Yellow)"
            text = f"{player}'s turn"
        self.status.config(text=text)
    
    def new_game(self):
        """New game - Poin 6: Fungsi"""
        self.model.reset()
        self.draw_board()
    
    def save_game(self):
        """Save game - Poin 6: Fungsi"""
        # Tentukan direktori saves
        import os
        saves_dir = os.path.join(os.path.dirname(__file__), '../../saves')
        os.makedirs(saves_dir, exist_ok=True)
        
        filename = filedialog.asksaveasfilename(
            initialdir=saves_dir,
            initialfile="game.json",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")]
        )
        
        if filename and self.model.save_game(filename):
            messagebox.showinfo("Success", "Game saved!")
        else:
            messagebox.showerror("Error", "Save failed!")
    
    def load_game(self):
        """Load game - Poin 6: Fungsi"""  
        filename = filedialog.askopenfilename()
        if filename and self.model.load_game(filename):
            self.draw_board()
            messagebox.showinfo("Success", "Game loaded!")
        else:
            messagebox.showerror("Error", "Load failed!")
    
    def set_black_bg(self):
        """Ubah background menjadi hitam"""
        self.current_bg = "black"
        self.current_fg = "white"
        self.update_all_widgets()
        messagebox.showinfo("Theme", "Background diubah menjadi Hitam!")
    
    def set_white_bg(self):
        """Ubah background menjadi putih"""
        self.current_bg = "white"
        self.current_fg = "black"
        self.update_all_widgets()
        messagebox.showinfo("Theme", "Background diubah menjadi Putih!")
    
    def update_all_widgets(self):
        """Update semua widget dengan warna baru"""
        self.master.configure(bg=self.current_bg)
        for widget in self.master.winfo_children():
            self.update_widget_colors(widget)
    
    def update_widget_colors(self, widget):
        """Recursively update widget colors"""
        try:
            widget.configure(bg=self.current_bg, fg=self.current_fg)
        except tk.TclError:
            pass
        
        for child in widget.winfo_children():
            self.update_widget_colors(child)

if __name__ == "__main__":
    root = tk.Tk()
    app = Connect4GUI(root)
    root.mainloop()