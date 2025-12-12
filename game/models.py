from django.db import models

class Game(models.Model):
    board = models.CharField(max_length=9, default='-' * 9)  # 9 cells
    current_turn = models.CharField(max_length=1, default='X')  # X always starts
    winner = models.CharField(max_length=1, null=True, blank=True)  # X, O, or D (draw)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def make_move(self, index, player):
        if self.winner:
            return False, "Game already finished."
        if player != self.current_turn:
            return False, "Not player's turn."
        if self.board[index] != '-':
            return False, "Cell occupied."

        board_list = list(self.board)
        board_list[index] = player
        self.board = ''.join(board_list)
        self.check_winner()

        if not self.winner:
            self.current_turn = 'O' if player == 'X' else 'X'

        self.save()
        return True, "Move accepted."

    def check_winner(self):
        b = self.board
        wins = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        for a,b1,c in wins:
            if b[a] != '-' and b[a] == b[b1] == b[c]:
                self.winner = b[a]
                return

        if '-' not in b:
            self.winner = 'D'  # Draw
