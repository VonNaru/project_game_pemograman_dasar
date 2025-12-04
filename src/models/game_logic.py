import json
import os

class Connect4Model:
    # Poin 1: Konstanta
    ROWS = 6
    COLS = 7
    
    def __init__(self):
        # Poin 2: Tipe Data & Konversi
        self.rows = int(self.ROWS)
        self.cols = int(self.COLS)
        
        # Poin 8: List 2D
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.current_turn = 1
        self.winner = None
        self.moves = 0  # Poin 1: Variabel
        
    def make_move(self, col):
        """Make a move"""
        # Poin 4: Pengkondisian & Poin 3: Operator
        if self.winner or col < 0 or col >= self.cols:
            return False
            
        # Poin 7: Perulangan
        for row in reversed(range(self.rows)):
            if self.board[row][col] == 0:
                self.board[row][col] = self.current_turn
                self.moves += 1  # Poin 3: Operator aritmatika
                
                # Poin 4: Pengkondisian
                if self.check_winner():
                    self.winner = self.current_turn
                else:
                    # Poin 3: Operator ternary
                    self.current_turn = 2 if self.current_turn == 1 else 1
                return True
        return False
    
    def check_winner(self):
        """Check winner dengan nested loop"""
        # Poin 7: Nested loop
        for row in range(self.rows):
            for col in range(self.cols):
                if self.board[row][col] != 0:
                    player = self.board[row][col]
                    # Poin 3: Operator logika
                    if (self._check_line(row, col, 1, 0, player) or    # Horizontal
                        self._check_line(row, col, 0, 1, player) or    # Vertical  
                        self._check_line(row, col, 1, 1, player) or    # Diagonal
                        self._check_line(row, col, 1, -1, player)):    # Diagonal
                        return player
        return 0
    
    def _check_line(self, row, col, dr, dc, player):
        """Check 4 in a line"""
        count = 1  # Current position
        
        # Check forward
        r, c = row + dr, col + dc
        while 0 <= r < self.rows and 0 <= c < self.cols and self.board[r][c] == player:
            count += 1
            r += dr
            c += dc
        
        # Check backward  
        r, c = row - dr, col - dc
        while 0 <= r < self.rows and 0 <= c < self.cols and self.board[r][c] == player:
            count += 1
            r -= dr
            c -= dc
        
        # Poin 3: Operator perbandingan
        return count >= 4
    
    def reset(self):
        """Reset game"""
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.current_turn = 1
        self.winner = None
        self.moves = 0
    
    # Poin 10: File Output
    def save_game(self, filename):
        """Save game"""
        try:
            # Poin 2: Dictionary & konversi tipe
            data = {
                'board': self.board,
                'turn': int(self.current_turn),
                'winner': int(self.winner) if self.winner else None,
                'moves': int(self.moves)
            }
            with open(filename, 'w') as f:
                json.dump(data, f)
            return True
        except Exception as e:
            # Poin 12: Exception Handling
            print(f"Save error: {e}")
            return False
    
    # Poin 9: File Input  
    def load_game(self, filename):
        """Load game"""
        try:
            # Poin 12: Exception handling
            if not os.path.exists(filename):
                raise FileNotFoundError("File not found")
                
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Poin 2: Konversi tipe data
            self.board = list(data['board'])
            self.current_turn = int(data['turn'])
            self.winner = int(data['winner']) if data['winner'] else None
            self.moves = int(data['moves'])
            return True
            
        except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
            print(f"Load error: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error loading game: {e}")
            return False