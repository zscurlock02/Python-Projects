import tkinter as tk
import random

class Minesweeper:
    def __init__(self, root, rows = 10, cols = 10, mines = 10):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.buttons = {}
        self.mine_positions = set()
        self.create_widgets()
        self.place_mines()
        
    def create_widgets(self):
        for r in range(self.rows):
            for c in range(self.cols):
                button = tk.Button(self.root, width = 3, height = 1, command = lambda r=r, c=c: self.reveal_cell(r, c))
                button.grid(row = r, column = c)
                button.bind("<Button-3>", lambda e, r=r, c=c: self.flag(r, c))
                self.buttons[(r, c)] = button
                
    def place_mines(self):
        while len(self.mine_positions) < self.mines:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            self.mine_positions.add((r, c))
            
    def reveal_cell(self, r, c):
        adj = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if (dr == 0 and dc == 0):
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    adj.append((nr, nc))
        return adj
    
def count_mines(self, r, c):
    return sum((nr, nc) in self.mine_positions for nr, nc in self.reveal_cell(r, c))

def flag(self, r, c):
    button = self.buttons[(r, c)]
    if button['text'] == 'F':
        button['text'] = ''
    else:
        button['text'] = 'F'
        
def game_over(self, won):
    for (r, c) in self.mine_positions:
        self.buttons[(r, c)]['text'] = 'M'
    msg = "You Win!" if won else "Game Over!"
    tk.Label(self.root, text=msg).grid(row=self.rows, column=0, columnspan=self.cols)
    
root = tk.Tk()
root.title("Minesweeper")
game = Minesweeper(root)
root.mainloop()