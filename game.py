import random

class VoltorbFlipGame:
    """Manage the mechanics and state of Voltorb Flip"""

    MIN_LEVEL = 1
    MAX_LEVEL = 8

    LEVEL_DIFFICULTY = {
        1: [(6, 14, 5, 0), (6, 15, 2, 2), (6, 14, 4, 1)],
        2: [(7, 12, 6, 0), (7, 13, 3, 2), (7, 12, 5, 1)],
        3: [(8, 10, 7, 0), (8, 11, 4, 2), (8, 10, 6, 1)],
        4: [(8, 10, 5, 2), (8, 10, 4, 3), (8, 9, 7, 1)],
        5: [(9, 8, 6, 2), (9, 8, 5, 3), (9, 9, 3, 4)],
        6: [(10, 7, 4, 4), (10, 6, 6, 3), (10, 7, 3, 5)],
        7: [(10, 6, 5, 4), (10, 6, 6, 3), (10, 6, 4, 5)],
        8: [(10, 6, 4, 5), (10, 5, 6, 4), (10, 5, 5, 5)]
    }

    def __init__(self) -> None:
        """Initialize the game variables"""
        self.board_size = 5
        self.level = 1
        self.round_coins = 0
        self.total_coins = 0
        self.game_over = False
        self.board: list[list[int]] = []
        self.revealed_tiles: list[list[bool]] = []

    def generate_board(self) -> None:
        """Generate a randomized board and reset the round"""

        zeros, ones, twos, threes = random.choice(
            self.LEVEL_DIFFICULTY[self.level]
        )

        tiles = [0] * zeros + [1] * ones + [2] * twos + [3] * threes

        random.shuffle(tiles)

        self.board = []

        for row in range(self.board_size):
            start = row * self.board_size
            end = start + self.board_size
            self.board.append(tiles[start:end])

        self.revealed_tiles = [
            [False] * self.board_size
            for _ in range(self.board_size)
        ]

        self.round_coins = 0
        self.game_over = False

    def get_row_clue(self, row: int) -> tuple[int, int]:
        """Return the sum and Voltorb count for a row"""
        row_values = self.board[row]

        total = sum(row_values)
        voltorbs = row_values.count(0)

        return total, voltorbs

    def get_column_clue(self, column: int) -> tuple[int, int]:
        """Return the sum and Voltorb count for a column"""
        column_values = []

        for row in range(self.board_size):
            column_values.append(self.board[row][column])

        total = sum(column_values)
        voltorbs = column_values.count(0)

        return total, voltorbs

    def reveal_tile(self, row: int, column: int) -> int:
        """Reveal a tile and return its hidden value"""
        self.revealed_tiles[row][column] = True
        return self.board[row][column]

    def update_coins(self, value: int) -> None:
        """Update the coins based on the revealed tiles"""

        if value == 0:
            self.round_coins = 0

        elif self.round_coins == 0:
            self.round_coins = value

        else:
            self.round_coins *= value

    def lose_round(self) -> None:
        """End the current round and reset the round coins"""

        self.game_over = True
        self.round_coins = 0

        if self.level > self.MIN_LEVEL:
            self.level -= 1

    def check_win(self) -> bool:
        """Determine if all multiplier tiles have been revealed"""

        for row in range(self.board_size):
            for column in range(self.board_size):
                if self.board[row][column] > 1:
                    if not self.revealed_tiles[row][column]:
                        return False

        return True

    def win_round(self) -> None:
        """End the round and bank the earned coins"""

        self.total_coins += self.round_coins
        self.game_over = True

        if self.level < self.MAX_LEVEL:
            self.level += 1