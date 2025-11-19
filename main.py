class TicTacToe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'  # Human is X, AI is O

    def print_board(self):
        for row in self.board:
            print(' | '.join(row))
            print('-' * 5)

    def available_moves(self):
        moves = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == ' ':
                    moves.append((i, j))
        return moves

    def make_move(self, row, col, player):
        if self.board[row][col] == ' ':
            self.board[row][col] = player
            return True
        return False

    def check_winner(self):
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != ' ':
                return row[0]

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != ' ':
                return self.board[0][col]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return self.board[0][2]

        return None

    def is_full(self):
        return all(cell != ' ' for row in self.board for cell in row)

    def minimax(self, depth, is_maximizing, alpha, beta):
        winner = self.check_winner()
        if winner == 'O':  # AI wins
            return 1
        elif winner == 'X':  # Human wins
            return -1
        elif self.is_full():
            return 0

        if is_maximizing:
            max_eval = -float('inf')
            for move in self.available_moves():
                self.board[move[0]][move[1]] = 'O'
                eval = self.minimax(depth + 1, False, alpha, beta)
                self.board[move[0]][move[1]] = ' '
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = float('inf')
            for move in self.available_moves():
                self.board[move[0]][move[1]] = 'X'
                eval = self.minimax(depth + 1, True, alpha, beta)
                self.board[move[0]][move[1]] = ' '
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return min_eval

    def get_best_move(self):
        best_val = -float('inf')
        best_move = None
        for move in self.available_moves():
            self.board[move[0]][move[1]] = 'O'
            move_val = self.minimax(0, False, -float('inf'), float('inf'))
            self.board[move[0]][move[1]] = ' '
            if move_val > best_val:
                best_val = move_val
                best_move = move
        return best_move
