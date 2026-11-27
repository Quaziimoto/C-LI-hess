class chessBoard:
    def __init__(self):
        self.board = self.create_board()
        self.letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    # creates the board w/ the piece positions
    def create_board(self):
        board = [[' ' for _ in range(8)] for _ in range(8)]
        # place rooks
        board[0][0] = 'R' # white rook 1
        board[0][7] = 'R' # white rook 2
        # place horsies
        board[0][1] = 'H' # white horse 1
        board[0][6] = 'H' # white horse 2
        # place bishops
        board[0][2] = 'B' # white bishop 1
        board[0][5] = 'B' # white bishop 2
        # place queen
        board[0][3] = 'Q' # white queen
        # place king
        board[0][4] = 'K' # white king
        # place pawns
        for i in range(8):
            board[1][i] = 'P' # white pawn

        # place black pieces
        # place rooks
        board[7][0] = 'r' # black rook 1
        board[7][7] = 'r' # black rook 2
        # place horsies
        board[7][1] = 'h' # black horse 1
        board[7][6] = 'h' # black horse 2
        # place bishops
        board[7][2] = 'b' # black bishop 1
        board[7][5] = 'b' # black bishop 2
        # place queen
        board[7][3] = 'q' # black queen
        # place king
        board[7][4] = 'k' # black king
        # place pawns
        for i in range(8):
            board[6][i] = 'p' # black pawn

        return board

    # prints the board
    def print_board(self):
        for row in self.board:
            print(' '.join(row))

    # assigns a label to each square on the board
    def to_label(self, row, col):
        letter = self.letters[col]
        number = 8 - row
        return letter + str(number)

    # converts a label back to row and column indices
    def from_label(self, label):
        col = self.letters.index(label[0])
        row = 8 - int(label[1])
        return row, col

    def in_bounds(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

class rook:
    symbol = "r"

    def __init__(self, color, position):
        self.color = color
        self.position = position

    def __str__(self):
        return self.symbol.upper if self.color == "white" else self.symbol.lower()
    
    def moves(self, board):
        moves = []
        row, col = self.position

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]  # down, up, right, left
        for dr, dc in directions:
            r, c = row + dr, col + dc
            while self.in_bounds(r, c):
                if board[r][c] == ' ':
                    moves.append((r, c))
                else:
                    break
                r, c = r + dr, c + dc
        return moves

def main():
    chess = chessBoard()
    chess.print_board()


if __name__ == "__main__":
    main()
    