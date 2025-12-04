import unittest
from src.game_logic import Connect4Model

class TestConnect4Model(unittest.TestCase):
    def setUp(self):
        self.game = Connect4Model()

    def test_initial_board(self):
        """Test that the board is initialized correctly."""
        self.assertEqual(len(self.game.board), 6)
        self.assertTrue(all(len(row) == 7 for row in self.game.board))

    def test_valid_move(self):
        """Test that a valid move is accepted."""
        self.assertTrue(self.game.make_move(0))
        self.assertEqual(self.game.board[5][0], 1)  # Player 1's move

    def test_invalid_move(self):
        """Test that an invalid move (column full) is rejected."""
        for _ in range(6):
            self.game.make_move(0)
        self.assertFalse(self.game.make_move(0))  # Column is full

    def test_turn_switching(self):
        """Test that turns switch correctly between players."""
        self.game.make_move(0)  # Player 1
        self.game.make_move(1)  # Player 2
        self.assertEqual(self.game.current_turn, 2)  # Next turn should be Player 2
        self.game.make_move(1)  # Player 2
        self.assertEqual(self.game.current_turn, 1)  # Next turn should be Player 1

    def test_horizontal_win(self):
        """Test horizontal win condition."""
        for col in range(4):
            self.game.make_move(col)  # Player 1
        self.assertEqual(self.game.check_winner(), 1)  # Player 1 should win

    def test_vertical_win(self):
        """Test vertical win condition."""
        for _ in range(4):
            self.game.make_move(0)  # Player 1
        self.assertEqual(self.game.check_winner(), 1)  # Player 1 should win

    def test_diagonal_win(self):
        """Test diagonal win condition."""
        self.game.make_move(0)  # Player 1
        self.game.make_move(1)  # Player 2
        self.game.make_move(1)  # Player 1
        self.game.make_move(2)  # Player 2
        self.game.make_move(2)  # Player 1
        self.game.make_move(3)  # Player 2
        self.game.make_move(2)  # Player 1
        self.game.make_move(3)  # Player 2
        self.game.make_move(3)  # Player 1
        self.game.make_move(4)  # Player 2
        self.game.make_move(3)  # Player 1
        self.assertEqual(self.game.check_winner(), 1)  # Player 1 should win

if __name__ == '__main__':
    unittest.main()