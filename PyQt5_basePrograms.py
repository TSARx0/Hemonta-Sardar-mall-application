# freesqldatabase.com
import mysql.connector
from mysql.connector import Error

# PyQt5
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QLabel, QStackedWidget, QWidget, QGraphicsView, QGraphicsScene, QGraphicsProxyWidget
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt


tracking = 0



# Text input box
class CustomLineEdit(QLineEdit):
    def __init__(self, parent=None, textInputBoxId=-1, windowPositionX=50, windowPositionY=10, windowSizeX=200, windowSizeY=50, echoMode="Normal", InputBoxPlaceholderText="Type here you fucker..."):
        super().__init__(parent)

        if echoMode == "Normal":
            self.setEchoMode(QLineEdit.Normal)
        elif echoMode == "Password":
            self.setEchoMode(QLineEdit.Password)
        elif echoMode == "NoEcho":
            self.setEchoMode(QLineEdit.NoEcho)
        elif echoMode == "PasswordEchoOnEdit":
            self.setEchoMode(QLineEdit.PasswordEchoOnEdit)

        # Position and size
        self.setGeometry(windowPositionX, windowPositionY, windowSizeX, windowSizeY)

        # Placeholder text (cannot be edited)
        self.setPlaceholderText(InputBoxPlaceholderText)

        # Placeholder color = red
        self.setStyleSheet("""
            QLineEdit {
                background-color: white;
            }
            QLineEdit::placeholder {
                color: red;
            }
        """)

        # Print text whenever it changes
        self.textChanged.connect(self.print_text)
        # Check for modes whenever the text changes
        self.textChanged.connect(self.debug_check_mode)

    def print_text(self, text):
        print(text)

    # Focus in → Yellow background
    def focusInEvent(self, event):
        self.setStyleSheet("""
            QLineEdit {
                background-color: yellow;
            }
            QLineEdit::placeholder {
                color: red;
            }
        """)
        super().focusInEvent(event)

    # Focus out → White background
    def focusOutEvent(self, event):
        self.setStyleSheet("""
            QLineEdit {
                background-color: white;
            }
            QLineEdit::placeholder {
                color: red;
            }
        """)
        super().focusOutEvent(event)

    # Check modes whenever the text changes
    def debug_check_mode(self, text):
        if text == "@admin=Normal":
            self.setEchoMode(QLineEdit.Normal)
        elif text == "@admin=Password":
            self.setEchoMode(QLineEdit.Password)
        elif text == "@admin=NoEcho":
            self.setEchoMode(QLineEdit.NoEcho)
        elif text == "@admin=PasswordEchoOnEdit":
            self.setEchoMode(QLineEdit.PasswordEchoOnEdit)



# Button
class CustomButton(QPushButton):
    def __init__(self, parent=None, buttonId=-1, windowPositionX=50, windowPositionY=10, windowSizeX=200, windowSizeY=50, buttonPlaceholderText="Sup fucker"):
        super().__init__(buttonPlaceholderText, parent)

        # Position and size
        self.setGeometry(windowPositionX, windowPositionY, windowSizeX, windowSizeY)

        # Connect click event
        self.clicked.connect(self.on_click)

        # Stylesheet for different states
        self.setStyleSheet("""
            QPushButton {
                background-color: green;
                border-radius: 3px;
            }
            QPushButton:hover {
                background-color: blue;
            }
            QPushButton:pressed {
                background-color: red;
            }
        """)

    def on_click(self):
        print("Yo yo yo... press me more... ah...", tracking)



# Label
class CustomLabel(QLabel):
    def __init__(self, parent=None, lebelId=-1, windowPositionX=50, windowPositionY=10, windowSizeX=200, windowSizeY=50, lebelText="Label", labelFontPointSize=50, fontColor="Red"):
        super().__init__(lebelText, parent)

        # Position and size
        self.setGeometry(windowPositionX, windowPositionY, windowSizeX, windowSizeY)

        # Font settings (default Python system font)
        font = QFont()
        font.setPointSize(labelFontPointSize)
        self.setFont(font)

        # Default color = red
        self.setStyleSheet(f"color: {fontColor};")

    def update_label(self, changeLebelText, changeLabelFontPointSize, changeFontColor):
        self.setStyleSheet(f"color: {changeFontColor};")



class Screen1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.input_box = CustomLineEdit(self)
        self.input_box.setGeometry(10, 10, 300, 60)

        self.button = CustomButton(self)
        self.button.setGeometry(10, 100, 400, 50)
        self.button.clicked.connect(lambda: stack.setCurrentIndex(1))

        self.labelInput = CustomLabel(self)
        self.labelInput.setGeometry(10, 400, 300, 60)


class Screen2(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.button = CustomButton(self)
        self.button.setGeometry(10, 100, 400, 50)
        self.button.clicked.connect(lambda: stack.setCurrentIndex(0))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        ''' Initialize basic settings '''
        # Set window title
        self.setWindowTitle("How you doin good lookin?")
        # Set fixed window size (800x600)
        self.setFixedSize(800, 600)
        # Set window position (x=10, y=10)
        self.move(10, 10)
        # Set window icon (make sure the file exists in same directory)
        self.setWindowIcon(QIcon("Assets\\Icon\\icon.ico"))  # or "icon.png"

        ''' Screen changing '''
        self.stack = QStackedWidget()

        self.screen1 = Screen1(self.stack)
        self.screen2 = Screen2(self.stack)

        self.stack.addWidget(self.screen1)
        self.stack.addWidget(self.screen2)

        self.setCentralWidget(self.stack)


    def MainWindow_textInputBox(self):
        self.textbox = CustomLineEdit(self, 1, 20, 300, 400, 60, "Type here you fucker...")

    def MainWindow_button(self):
        self.button = CustomButton(self, 1, 20, 300, 400, 60, "Sup fucker")





if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())





