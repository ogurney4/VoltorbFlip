from PyQt6.QtWidgets import QWidget
from gui import Ui_Form
from game import VoltorbFlipGame
from game_stats import GameStats

class Logic(QWidget, Ui_Form):
    """Manage the voltorb flip interface and user interactions"""

    def __init__(self) -> None:
        """Initialize the game and window and its widgets"""
        super().__init__()
        self.setupUi(self)

        self.game = VoltorbFlipGame()
        self.stats = GameStats()
        self.player_name = ""
        self.session_started = False

        self.button_quit.clicked.connect(self.close)
        self.button_new_game.clicked.connect(self.new_game)

        for row in range(self.game.board_size):
            for column in range(self.game.board_size):
                button = getattr(self, f"button_tile_{row}_{column}")
                button.clicked.connect(
                    lambda checked, r=row, c=column: self.tile_clicked(r, c)
                )

    def new_game(self) -> None:
        """Start a new round of Voltorb Flip and load saved coins on the first round"""

        if not self.validate_name():
            return

        if not self.session_started:
            try:
                self.game.total_coins = self.stats.load_coins(self.player_name)

            except (OSError, ValueError, KeyError):
                self.label_message.setText("Unable to load saved coins.")
                return

            self.game.level = 1
            self.session_started = True

        self.game.generate_board()
        self.reset_tiles()
        self.update_clues()
        self.update_score()

        self.input_name.setEnabled(False)
        self.button_new_game.setText("Continue")
        self.button_new_game.setEnabled(False)

        self.label_message.setText(f"Good luck, {self.player_name}!")



    def update_clues(self) -> None:
        """Display the row and column clues of the game board"""

        for row in range(self.game.board_size):
            total, voltorbs = self.game.get_row_clue(row)
            label = getattr(self, f"label_row_{row}")
            label.setText(f"Sum: {total}\nVoltorbs: {voltorbs}")

        for column in range(self.game.board_size):
            total, voltorbs = self.game.get_column_clue(column)
            label = getattr(self, f"label_column_{column}")
            label.setText(f"Sum: {total}\nVoltorbs: {voltorbs}")

    def tile_clicked(self, row: int, column: int) -> None:
        """Reveal the selected tile and update its button"""

        if not self.game.board:
            self.label_message.setText("Start a new game first!")
            return

        if self.game.game_over:
            return

        if self.game.revealed_tiles[row][column]:
            return

        current_level = self.game.level

        value = self.game.reveal_tile(row, column)
        button = getattr(self, f"button_tile_{row}_{column}")

        if value == 0:
            self.game.lose_round()
            self.reveal_board()
            self.update_score()
            self.label_message.setText("You hit a Voltorb! Game Over!")
            self.save_statistics(current_level, "Loss")
            return

        button.setText(str(value))
        self.game.update_coins(value)
        self.update_score()

        if self.game.check_win():
            self.game.win_round()
            self.reveal_board()
            self.update_score()
            self.label_message.setText("You won the round!")
            self.save_statistics(current_level, "Win")

    def reset_tiles(self) -> None:
        """Reset all tile buttons to the hidden state"""

        for row in range(self.game.board_size):
            for column in range(self.game.board_size):
                button = getattr(self, f"button_tile_{row}_{column}")
                button.setText("?")
                button.setEnabled(True)

    def update_score(self) -> None:
        """Update the displayed level and coin totals."""

        self.label_level.setText(f"Level: {self.game.level}")
        self.label_round_coins.setText(
            f"Round Coins: {self.game.round_coins}"
        )
        self.label_total_coins.setText(
            f"Total Coins: {self.game.total_coins}"
        )

    def reveal_board(self) -> None:
        """Reveal all the tiles and disable the game board"""

        for row in range(self.game.board_size):
            for column in range(self.game.board_size):
                value = self.game.board[row][column]
                button = getattr(self, f"button_tile_{row}_{column}")

                if value == 0:
                    button.setText("V")
                else:
                    button.setText(str(value))

                button.setEnabled(False)

        self.button_new_game.setEnabled(True)

    def validate_name(self) -> bool:
        """Validate the user's name before starting a game"""

        name = self.input_name.text().strip()

        if not name:
            self.label_message.setText("Please enter your name!")
            self.input_name.setFocus()
            return False

        if not name.replace(" ", "").isalpha():
            self.label_message.setText("Enter letters only!")
            self.input_name.setFocus()
            return False

        self.player_name = name
        return True

    def save_statistics(self, level: int, result: str) -> None:
        """Save completed round statisticsand handle file errors"""

        try:
            self.stats.save_round(
                self.player_name,
                level,
                result,
                self.game.round_coins,
                self.game.total_coins,
            )

        except OSError:
            self.label_message.setText(f"{result}! Unable to save statistics!")