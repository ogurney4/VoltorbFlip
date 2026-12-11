import csv
import os
from datetime import datetime

class GameStats:
    """Manage player statistics and CSV file storage"""

    def __init__(self) -> None:
        """Initialize the statistics file name"""

        self.filename = "stats.csv"

    def save_round(self, player_name: str, level: int, result: str, round_coins: int, total_coins: int) -> None:
        """Save the results of a completed round to a CSV file"""

        file_exists = os.path.exists(self.filename)

        with open(self.filename, 'a', newline='', encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(self.filename) == 0:
                writer.writerow([
                    "Player Name",
                    "Date and Time",
                    "Level",
                    "Result",
                    "Round Coins",
                    "Total Coins"
                ])

            writer.writerow([
                player_name,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                level,
                result,
                round_coins,
                total_coins
            ])

    def load_coins(self, player_name: str) -> int:
        """Load the player's most recently saved total coins"""

        total_coins = 0

        if not os.path.isfile(self.filename):
            return 0

        with open(self.filename, "r", newline='', encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["Player Name"].casefold() == player_name.casefold():
                    total_coins = int(row["Total Coins"])

        return total_coins
