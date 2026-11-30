from typing import Optional

LETTERS = "abcdefgh"
BACK_RANK = "RHBQKBHR"  # piece order from file a to file h

def move_piece(board, from_row, from_col, to_row, to_col):
    if not (in_bounds(from_row, from_col) and in_bounds(to_row, to_col)):
        return False

    piece = board[from_row][from_col]
    if piece is None or (to_row, to_col) not in piece.moves(board):
        return False

    board[to_row][to_col] = piece
    board[from_row][from_col] = None
    piece.position = (to_row, to_col)
    return True


def in_bounds(row, col):
    return 0 <= row < 8 and 0 <= col < 8


class Piece:
    """Base class for all pieces. Pieces without their own class yet use this directly."""
    symbol = "?"

    def __init__(self, color, position, symbol=None):
        self.color = color
        self.position = position  # (row, col)
        if symbol is not None:
            self.symbol = symbol

    def __str__(self):
        return self.symbol.upper() if self.color == "white" else self.symbol.lower()

    def is_enemy(self, other):
        return other is not None and other.color != self.color

    def can_land_on(self, board, r, col):
        """True if this piece may move to (r, col): the square is empty or holds an enemy."""
        target = board[r][col]
        return target is None or self.is_enemy(target)

    def moves(self, board):
        return []  # not implemented for this piece yet


class SlidingPiece(Piece):
    """A piece that moves any number of squares along its directions (rook, bishop, queen)."""
    directions: tuple[tuple[int, int], ...] = ()

    def moves(self, board):
        moves = []
        row, col = self.position
        for dr, dc in self.directions:
            r, c = row + dr, col + dc
            while in_bounds(r, c):
                target = board[r][c]
                if target is None:
                    moves.append((r, c))
                else:
                    if self.is_enemy(target):
                        moves.append((r, c))  # capture, then stop
                    break
                r, c = r + dr, c + dc
        return moves


class Rook(SlidingPiece):
    rook_value = 5
    symbol = "r"
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))  # down, up, right, left


class Horsie(Piece):
    horise_value = 3
    symbol = "h"
    jumps = ((2, 1), (2, -1), (-2, 1), (-2, -1),
             (1, 2), (1, -2), (-1, 2), (-1, -2))
    horsie_value = 3
    symbol = "h"

    def moves(self, board):
        row, col = self.position
        return [
            (r, c)
            for dr, dc in self.jumps
            for r, c in [(row + dr, col + dc)]
            if in_bounds(r, c) and self.can_land_on(board, r, c)
        ]

class Pawn(Piece):
    pawn_value = 1
    symbol = "p"

    def moves(self, board):
        row, col = self.position
        direction = -1 if self.color == "white" else 1
        moves = []

        # Move forward one square
        if in_bounds(row + direction, col) and board[row + direction][col] is None:
            moves.append((row + direction, col))

            # Move forward two squares from starting position
            starting_row = 6 if self.color == "white" else 1
            if row == starting_row and board[row + 2 * direction][col] is None:
                moves.append((row + 2 * direction, col))

        # Capture diagonally
        for dc in [-1, 1]:
            new_col = col + dc
            if in_bounds(row + direction, new_col):
                target = board[row + direction][new_col]
                if target is not None and self.is_enemy(target):
                    moves.append((row + direction, new_col))

        return moves


PIECE_CLASSES = {"R": Rook, "H": Horsie, "P": Pawn}


def make_piece(letter, color, position):
    cls = PIECE_CLASSES.get(letter)
    if cls is not None:
        return cls(color, position)
    return Piece(color, position, symbol=letter)


class ChessBoard:
    def __init__(self):
        self.board = self.create_board()

    # creates the board w/ the piece positions; row 0 is rank 8 (black), row 7 is rank 1 (white)
    def create_board(self):
        board: list[list[Optional[Piece]]] = [[None] * 8 for _ in range(8)]
        for color, back_row, pawn_row in (("black", 0, 1), ("white", 7, 6)):
            for col, letter in enumerate(BACK_RANK):
                board[back_row][col] = make_piece(letter, color, (back_row, col))
                board[pawn_row][col] = make_piece("P", color, (pawn_row, col))
        return board

    # prints the board with rank and file labels
    def print_board(self):
        for i, row in enumerate(self.board):
            print(8 - i, " ".join(str(p) if p else "." for p in row))
        print(" ", " ".join(LETTERS))

    # assigns a label to each square on the board
    @staticmethod
    def to_label(row, col):
        return f"{LETTERS[col]}{8 - row}"

    # converts a label back to row and column indices
    @staticmethod
    def from_label(label):
        if (len(label) != 2 or label[0] not in LETTERS
            or label[1] not in "12345678"):
            raise ValueError("Invalid square label")
        return 8 - int(label[1]), LETTERS.index(label[0])


def main():
    chess = ChessBoard()
    chess.print_board()
    while True:
        move = input("Move (e.g. a2 a4), or q to quit: ").strip().lower()
        if move == "q":
            break

        squares = move.split()
        if len(squares) != 2:
            print("Enter a starting square and a destination, such as a2 a4.")
            continue

        try:
            from_row, from_col = chess.from_label(squares[0])
            to_row, to_col = chess.from_label(squares[1])
        except (ValueError, IndexError):
            print("Squares must use file a-h and rank 1-8.")
            continue

        if not move_piece(chess.board, from_row, from_col, to_row, to_col):
            print("Illegal move.")
            continue

        chess.print_board()


if __name__ == "__main__":
    main()
