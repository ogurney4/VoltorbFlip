from PyQt6.QtWidgets import QApplication
from logic import Logic

def main() -> None:
    """Launch the Voltorb flip application"""
    application = QApplication([])
    window = Logic()
    window.setWindowTitle("Voltorb Flip")
    window.setFixedSize(600, 650)
    window.show()
    application.exec()

if __name__ == "__main__":
    main()