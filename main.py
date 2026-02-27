# freesqldatabase.com
import mysql.connector
from mysql.connector import Error

# PyQt5
import sys, time, copy, os
from datetime import datetime
from PyQt5.QtWidgets import * #QApplication, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QLabel, QStackedWidget, QWidget, QGraphicsView, QGraphicsScene, QGraphicsProxyWidget, QListWidget, QScrollArea
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal



# Existing products list
'''
    id INT AUTO_INCREMENT PRIMARY KEY,
    productCode VARCHAR(50) UNIQUE,
    productCategoryName VARCHAR(100),
    productBrandName VARCHAR(100),
    productSKU VARCHAR(30),
    productPrice FLOAT,
    productNumbers INT,
    productDataLastUpdateTime DATETIME
'''
globalVariable_existingProductEntryListForDatabase = [
    ["8941100296592", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 0, "2026-02-23 09:00:00"],
    ["8941100294543", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 0, "2026-02-23 09:00:00"],
    ["8941100294574", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 14, "2026-02-23 09:00:00"],
    ["89411002965921", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 0, "2026-02-23 09:00:00"],
    ["89411002945432", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 0, "2026-02-23 09:00:00"],
    ["89411002945743", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 0, "2026-02-23 09:00:00"],
    ["89411002965924", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 0, "2026-02-23 09:00:00"],
    ["89411002945435", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 0, "2026-02-23 09:00:00"],
    ["89411002945746", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 0, "2026-02-23 09:00:00"],
    ["89411002965927", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 0, "2026-02-23 09:00:00"],
    ["89411002945438", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 0, "2026-02-23 09:00:00"],
    ["89411002945749", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 1, "2026-02-23 09:00:00"],
    ["894110029659211", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 1, "2026-02-23 09:00:00"],
    ["894110029454322", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 1, "2026-02-23 09:00:00"],
    ["894110029457433", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 1, "2026-02-23 09:00:00"],
    ["8941100296592144", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 1, "2026-02-23 09:00:00"],
    ["8941100294543255", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 1, "2026-02-23 09:00:00"],
    ["8941100294574366", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 1, "2026-02-23 09:00:00"],
    ["8941100296592477", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 1, "2026-02-23 09:00:00"],
    ["8941100294543588", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 1, "2026-02-23 09:00:00"],
    ["8941100294574699", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 1, "2026-02-23 09:00:00"],
    ["8941100296592700", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "150g BIB", 120, 1, "2026-02-23 09:00:00"],
    ["8941100294543812", "Nestle Good food Good Life Starter Infant Formula", "LACTOGEN 1", "180g BIB", 130, 1, "2026-02-23 09:00:00"],
    ["8941100294574921", "Nestle Good food Good Life Follow-up Formula", "LACTOGEN 2", "180g BIB", 160, 1, "2026-02-23 09:00:00"]
]



# Global variables
# Database
globalVariable_database_tableNames = ["HemontaSardarMallAdminTable", "HemontaSardarMallUserTable", "HemontaSardarMallProductTable"]
globalVariable_productDatabase = {}

# Program
globalVariable_textInputBoxText = {}
globalVariable_userLoggedInState = True
globalVariable_currentUserData = {"id":-1, "username":"", "password":""}




''' Initial product data fetching from server database '''
# Connect to freeSQLdatabase.com
globalVariable_temp_establishConnectionWithServerTemp = False
for temp_iiTemp in range(0, 2000):
    try:
        temp_connectionTo_freesqldatabase = True
        try:
            connection = mysql.connector.connect(
                host="sql12.freesqldatabase.com",
                user="sql12818087",
                password="vUtnzqHEWf",
                database="sql12818087",
                port=3306
            )

            if connection.is_connected():
                print("🪲【FreeSQLdatabase】 Connected to MySQL")
                cursor = connection.cursor()

                temp_connectionTo_freesqldatabase = True

        except Error as e:
            print("🪲【FreeSQLdatabase】 Error:", e)

        if temp_connectionTo_freesqldatabase == True:
            ''' Creating a new table '''

            cursor.execute(f"""CREATE TABLE IF NOT EXISTS {globalVariable_database_tableNames[2]} (
                id INT AUTO_INCREMENT PRIMARY KEY,
                productCode VARCHAR(50) UNIQUE,
                productCategoryName VARCHAR(100),
                productBrandName VARCHAR(100),
                productSKU VARCHAR(30),
                productPrice FLOAT,
                productNumbers INT,
                productDataLastUpdateTime DATETIME
            )
            """)

            connection.commit()
            print("🪲【FreeSQLdatabase】 Table created.")


            ''' Inserting data into table '''
            for i in range(0, len(globalVariable_existingProductEntryListForDatabase)):
                try:
                    insert_query = f"""
                    INSERT INTO {globalVariable_database_tableNames[2]}
                    (productCode, productCategoryName, productBrandName, productSKU, productPrice, productNumbers, productDataLastUpdateTime)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """

                    values = (
                        globalVariable_existingProductEntryListForDatabase[i][0],
                        globalVariable_existingProductEntryListForDatabase[i][1],
                        globalVariable_existingProductEntryListForDatabase[i][2],
                        globalVariable_existingProductEntryListForDatabase[i][3],
                        globalVariable_existingProductEntryListForDatabase[i][4],
                        globalVariable_existingProductEntryListForDatabase[i][5],
                        globalVariable_existingProductEntryListForDatabase[i][6]
                    )

                    cursor.execute(insert_query, values)
                    connection.commit()

                    print("🪲【FreeSQLdatabase】 Data inserted.")
                except:
                    print("🪲【FreeSQLdatabase】 Data may already exists.")


            ''' Read data from a table '''
            cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[2]}")

            results = cursor.fetchall()

            print(f"        {results}\n")

            temp_productDatabaseDictionary = {}
            for row in results:
                temp_productDatabaseDictionary.update({f"{row[1]}": [int(row[0]), f"{row[2]}", f"{row[3]}", f"{row[4]}", float(row[5]), int(row[6]), f"{row[7]}"]})

            print(temp_productDatabaseDictionary)
            globalVariable_productDatabase = temp_productDatabaseDictionary


            print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

            cursor.close()
            connection.close()

            print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")

            globalVariable_temp_establishConnectionWithServerTemp = True

            print("Initial database connection successful")

            break

    except Error as e:
        print("🪲【FreeSQLdatabase】 ", e)
        print("🪲【FreeSQLdatabase】 Error occurred, trying again...")



# Text input box
class CustomLineEdit(QLineEdit):
    def __init__(self, parent=None, textInputBoxId=-1, windowPositionX=50, windowPositionY=10, windowSizeX=200, windowSizeY=50, echoMode="Normal", textInputBoxPlaceholderText="Type here you fucker...", textInputBoxlabelFontPointSize=12, textInputBoxTextPadding=12, textInputBoxTextPaddingIncrementVariable=10):
        super().__init__(parent)

        self.textInputBoxId = textInputBoxId
        self.textInputBoxTextPadding = textInputBoxTextPadding
        self.textInputBoxTextPaddingIncrementVariable = textInputBoxTextPaddingIncrementVariable

        # Global variable
        global globalVariable_textInputBoxText

        globalVariable_textInputBoxText.update({self.textInputBoxId: ""})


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

        # Font settings (default Python system font)
        font = QFont()
        font.setPointSize(textInputBoxlabelFontPointSize)
        self.setFont(font)

        # Placeholder text (cannot be edited)
        self.setPlaceholderText(textInputBoxPlaceholderText)

        # Placeholder color = red
        self.setStyleSheet(f"""
            QLineEdit {{
                background-color: white;
                padding-left: {self.textInputBoxTextPadding + self.textInputBoxTextPaddingIncrementVariable}px;
                padding-right: {self.textInputBoxTextPadding}px;
                padding-top: 5px;
                padding-bottom: 5px;
            }}
            QLineEdit::placeholder {{
                color: red;
            }}
        """)

        # Print text whenever it changes
        self.textChanged.connect(self.print_text)
        # Check for modes whenever the text changes
        self.textChanged.connect(self.debug_check_mode)

    def print_text(self, text):
        # Global variable
        global globalVariable_textInputBoxText

        globalVariable_textInputBoxText.update({self.textInputBoxId: text})
        print(f"globalInputBoxVariable = {globalVariable_textInputBoxText}")

    # Focus in → Yellow background
    def focusInEvent(self, event):
        self.setStyleSheet(f"""
            QLineEdit {{
                background-color: yellow;
                padding-left: {self.textInputBoxTextPadding}px;
                padding-right: {self.textInputBoxTextPadding}px;
                padding-top: 5px;
                padding-bottom: 5px;
            }}
            QLineEdit::placeholder {{
                color: red;
            }}
        """)
        super().focusInEvent(event)

    # Focus out → White background
    def focusOutEvent(self, event):
        self.setStyleSheet(f"""
            QLineEdit {{
                background-color: white;
                padding-left: {self.textInputBoxTextPadding + self.textInputBoxTextPaddingIncrementVariable}px;
                padding-right: {self.textInputBoxTextPadding}px;
                padding-top: 5px;
                padding-bottom: 5px;
            }}
            QLineEdit::placeholder {{
                color: red;
            }}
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
    def __init__(self, parent=None, buttonId=-1, windowPositionX=50, windowPositionY=10, windowSizeX=200, windowSizeY=50, buttonPlaceholderText="Sup fucker", buttonFontPointSize=14, buttonBackgroundColor="green", buttonFontColor="white", buttonHoverBackgroundColor="red", buttonHoverFontColor="white", buttonPressedBackgroundColor="blue", buttonPressedFontColor="white"):
        super().__init__(buttonPlaceholderText, parent)

        # Position and size
        self.setGeometry(windowPositionX, windowPositionY, windowSizeX, windowSizeY)

        # Font settings (default Python system font)
        font = QFont()
        font.setPointSize(buttonFontPointSize)
        self.setFont(font)

        # Connect click event
        self.clicked.connect(self.on_click)

        # Stylesheet for different states
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {buttonBackgroundColor};
                border: 1px solid #0b52d6;
                border-radius: 6px;
                color: {buttonFontColor};
                font-weight: normal;
            }}
            QPushButton:hover {{
                background-color: {buttonHoverBackgroundColor};
                color: {buttonHoverFontColor};
            }}
            QPushButton:pressed {{
                background-color: {buttonPressedBackgroundColor};
                color: {buttonPressedFontColor};
            }}
        """)

    def on_click(self):
        pass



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

    def update_label(self, changeLebelText="", changeLabelFontPointSize=12, changeFontColor="Red"):
        self.setText(f"{changeLebelText}")



'''
Screen1 -> Login screen
Screen2 -> Home page
'''



# Screen0 -> Establish server connection screen
class Screen0(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website background
        self.Screen0_wallpaperImage = QLabel(self)
        self.Screen0_wallpaperImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen0_Wallpaper1_EstablishServerConnectionMessage1.png")
        self.Screen0_wallpaperImage.setPixmap(pixmap.scaled(
            self.Screen0_wallpaperImage.width(),
            self.Screen0_wallpaperImage.height()
        ))

        QTimer.singleShot(0, self.establishConnection)

    def establishConnection(self):
        global globalVariable_temp_establishConnectionWithServerTemp, globalVariable_database_tableNames, globalVariable_existingProductEntryListForDatabase, globalVariable_productDatabase

        if globalVariable_temp_establishConnectionWithServerTemp == True:
            temp_establishConnectionToServerCount = 0

            # Connect to freeSQLdatabase.com
            while True:
                try:
                    temp_connectionTo_freesqldatabase = True
                    try:
                        connection = mysql.connector.connect(
                            host="sql12.freesqldatabase.com",
                            user="sql12818087",
                            password="vUtnzqHEWf",
                            database="sql12818087",
                            port=3306
                        )

                        if connection.is_connected():
                            print("🪲【FreeSQLdatabase】 Connected to MySQL")
                            cursor = connection.cursor()

                            temp_connectionTo_freesqldatabase = True

                    except Error as e:
                        print("🪲【FreeSQLdatabase】 Error:", e)

                    if temp_connectionTo_freesqldatabase == True:
                        ''' Creating a new table '''
                        cursor.execute(f"""CREATE TABLE IF NOT EXISTS {globalVariable_database_tableNames[0]} (
                            id INT AUTO_INCREMENT PRIMARY KEY,
                            username VARCHAR(15) UNIQUE,
                            password VARCHAR(15) UNIQUE
                        )
                        """)

                        connection.commit()
                        print("🪲【FreeSQLdatabase】 Table created.")

                        cursor.execute(f"""CREATE TABLE IF NOT EXISTS {globalVariable_database_tableNames[1]} (
                            id INT AUTO_INCREMENT PRIMARY KEY,
                            username VARCHAR(15) UNIQUE,
                            password VARCHAR(15) UNIQUE
                        )
                        """)

                        connection.commit()
                        print("🪲【FreeSQLdatabase】 Table created.")

                        cursor.execute(f"""CREATE TABLE IF NOT EXISTS {globalVariable_database_tableNames[2]} (
                            id INT AUTO_INCREMENT PRIMARY KEY,
                            productCode VARCHAR(50) UNIQUE,
                            productCategoryName VARCHAR(100),
                            productBrandName VARCHAR(100),
                            productSKU VARCHAR(30),
                            productPrice FLOAT,
                            productDataLastUpdateTime DATETIME
                        )
                        """)

                        connection.commit()
                        print("🪲【FreeSQLdatabase】 Table created.")

                        try:
                            ''' Inserting data into table '''
                            insert_query = f"""
                                INSERT INTO {globalVariable_database_tableNames[0]}
                                (username, password)
                                VALUES (%s, %s)
                                """

                            values = (
                                "@Sardar_admin",
                                "@123"
                            )

                            cursor.execute(insert_query, values)
                            connection.commit()
                            print("🪲【FreeSQLdatabase】 Data inserted.")
                        except:
                            print("🪲【FreeSQLdatabase】 Data may already exists.")

                        try:
                            insert_query = f"""
                                INSERT INTO {globalVariable_database_tableNames[1]}
                                (username, password)
                                VALUES (%s, %s)
                                """

                            values = (
                                "tds",
                                "123"
                            )

                            cursor.execute(insert_query, values)
                            connection.commit()
                            print("🪲【FreeSQLdatabase】 Data inserted.")
                        except:
                            print("🪲【FreeSQLdatabase】 Data may already exists.")

                        try:
                            insert_query = f"""
                                INSERT INTO {globalVariable_database_tableNames[1]}
                                (username, password)
                                VALUES (%s, %s)
                                """

                            values = (
                                "@Sardar_admin",
                                "@123"
                            )

                            cursor.execute(insert_query, values)
                            connection.commit()
                            print("🪲【FreeSQLdatabase】 Data inserted.")
                        except:
                            print("🪲【FreeSQLdatabase】 Data may already exists.")


                        ''' Read data from a table '''
                        cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[2]}")

                        results = cursor.fetchall()

                        print(f"        {results}\n")

                        temp_productDatabaseDictionary = {}
                        for row in results:
                            temp_productDatabaseDictionary.update({f"{row[1]}": [int(row[0]), f"{row[2]}", f"{row[3]}", f"{row[4]}", float(row[5]), int(row[6]), f"{row[7]}"]})

                        print(temp_productDatabaseDictionary)
                        globalVariable_productDatabase = temp_productDatabaseDictionary


                        print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

                        cursor.close()
                        connection.close()

                        print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")

                        print("Server connection successful")
                        break

                except:
                    print("🪲【FreeSQLdatabase】 Error occurred, trying again...")

                if temp_establishConnectionToServerCount < 20000:
                    temp_establishConnectionToServerCount += 1
                else:
                    break


            if temp_establishConnectionToServerCount < 20000:
                # Go to Screen 1 -> Login page
                self.stack.setCurrentIndex(2)
            else:
                self.stack.setCurrentIndex(1)

        elif globalVariable_temp_establishConnectionWithServerTemp == False:
            self.stack.setCurrentIndex(1)



class Screen0_1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website background
        self.Screen0_wallpaperImage = QLabel(self)
        self.Screen0_wallpaperImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen0_1_Wallpaper1_EstablishServerConnectionMessage1.png")
        self.Screen0_wallpaperImage.setPixmap(pixmap.scaled(
            self.Screen0_wallpaperImage.width(),
            self.Screen0_wallpaperImage.height()
        ))

        # Button
        # Restart button
        self.Screen0_1_quitApplicationButton = CustomButton(self, 1, 1, 1, 1, 1, "Restart", 32, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen0_1_quitApplicationButton.setGeometry(510, 550, 280, 100)

        self.Screen0_1_quitApplicationButton.clicked.connect(self.restartApplication)

    def restartApplication(self):
        os.startfile(sys.argv[0])
        time.sleep(2)
        QApplication.quit()



# Screen1 -> Login screen
class Screen1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website background
        self.Screen1_titleImage = QLabel(self)
        self.Screen1_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen1_wallpaper1.png")
        self.Screen1_titleImage.setPixmap(pixmap.scaled(
            self.Screen1_titleImage.width(),
            self.Screen1_titleImage.height()
        ))

        # Input text box
        # Username/Email field
        self.Screen1_usernameOrEmailInputBox = CustomLineEdit(self, 1, 1, 1, 1, 1, "Normal", "Type your Username", 15, 14, 40)
        self.Screen1_usernameOrEmailInputBox.setGeometry(480, 380, 350, 60)
        # Password field
        self.Screen1_PasswordInputBox = CustomLineEdit(self, 2, 1, 1, 1, 1, "Password", "Type your Password", 15, 14, 40)
        self.Screen1_PasswordInputBox.setGeometry(480, 450, 350, 60)

        # Label
        # Error message label
        self.Screen1_errorMessageLabel = CustomLabel(self, 1, 1, 1, 1, 1, "", 13, "Red")
        self.Screen1_errorMessageLabel.setGeometry(533, 505, 300, 40)

        # Button
        # Login button
        self.Screen1_loginButton = CustomButton(self, 1, 1, 1, 1, 1, "Login", 20, "green", "#ffffff", "blue", "#ffffff", "#880015", "#ffffff")
        self.Screen1_loginButton.setGeometry(555, 545, 200, 60)

        self.Screen1_loginButton.clicked.connect(self.connectToFreeSQLdatabase)



        # Connecting sign
        self.Screen1_connectingSignImage = QLabel(self)
        self.Screen1_connectingSignImage.setGeometry(10, 10, 190, 100)

        pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1a.png")
        self.Screen1_connectingSignImage.setPixmap(pixmap.scaled(
            self.Screen1_connectingSignImage.width(),
            self.Screen1_connectingSignImage.height()
        ))

    def connectToFreeSQLdatabase(self):
        global globalVariable_database_tableNames, globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        # Change sing to waiting sign for the code block to finish
        pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1b.png")
        self.Screen1_connectingSignImage.setPixmap(
            pixmap.scaled(self.Screen1_connectingSignImage.width(), self.Screen1_connectingSignImage.height())
        )
        QApplication.processEvents()

        try:
            connectionTo_freesqldatabase = False

            ''' Connecting to https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

            try:
                connection = mysql.connector.connect(
                    host="sql12.freesqldatabase.com",
                    user="sql12818087",
                    password="vUtnzqHEWf",
                    database="sql12818087",
                    port=3306
                )

                if connection.is_connected():
                    print("🪲【FreeSQLdatabase】 Connected to MySQL")
                    cursor = connection.cursor()

                    connectionTo_freesqldatabase = True

            except Error as e:
                print("🪲【FreeSQLdatabase】 Error:", e)

                pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1a.png")
                self.Screen1_connectingSignImage.setPixmap(
                    pixmap.scaled(self.Screen1_connectingSignImage.width(), self.Screen1_connectingSignImage.height())
                )
                QApplication.processEvents()

            ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

            if connectionTo_freesqldatabase == True:
                ''' Read data from a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

                cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[1]}")

                results = cursor.fetchall()

                print(f"        {results}\n")

                temp_tick = False
                tempList_currentUserData = ()
                for row in results:
                    if (row[1] == globalVariable_textInputBoxText[1].strip()):
                        if (row[2] == globalVariable_textInputBoxText[2]):
                            print(f"Successfully logged in (username: {globalVariable_textInputBoxText[1].strip()})")
                            tempList_currentUserData = list(row)

                            temp_tick = True
                            break

                if temp_tick == False:
                    print("Wrong Username/Email or Password")
                    self.Screen1_errorMessageLabel.update_label("Username or Password is wrong")

                    pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1a.png")
                    self.Screen1_connectingSignImage.setPixmap(
                        pixmap.scaled(self.Screen1_connectingSignImage.width(),
                                      self.Screen1_connectingSignImage.height())
                    )
                    QApplication.processEvents()

                elif temp_tick == True:
                    self.Screen1_errorMessageLabel.update_label("")


                ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

                ''' Closing connection with https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

                print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

                cursor.close()
                connection.close()

                print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")

                ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

                if temp_tick == True:
                    self.Screen1_PasswordInputBox.setText("")

                    globalVariable_userLoggedInState = True
                    globalVariable_currentUserData["id"]= tempList_currentUserData[0]
                    globalVariable_currentUserData["username"] = tempList_currentUserData[1]
                    globalVariable_currentUserData["password"] = tempList_currentUserData[2]

                    print(globalVariable_currentUserData)


                    pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1a.png")
                    self.Screen1_connectingSignImage.setPixmap(
                        pixmap.scaled(self.Screen1_connectingSignImage.width(),
                                      self.Screen1_connectingSignImage.height())
                    )
                    QApplication.processEvents()

                    # Go to Screen 2 -> Home page
                    self.stack.setCurrentIndex(3)

        except:
            print("🪲【FreeSQLdatabase】 Error occurred")

            pixmap = QPixmap("Assets//Signs//Screen1_connectingSign_1a.png")
            self.Screen1_connectingSignImage.setPixmap(
                pixmap.scaled(self.Screen1_connectingSignImage.width(), self.Screen1_connectingSignImage.height())
            )
            QApplication.processEvents()



# Screen2 -> Home page
class Screen2(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website title
        self.Screen2_titleImage = QLabel(self)
        self.Screen2_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_wallpaper2.png")
        self.Screen2_titleImage.setPixmap(pixmap.scaled(
            self.Screen2_titleImage.width(),
            self.Screen2_titleImage.height()
        ))

        # Button
        # Customer checkout / Product register button
        self.Screen2_customerCheckoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Checkout / Register", 30, "#880015", "#ffffff", "#E30023", "#ffffff", "#4D000C", "#ffffff")
        self.Screen2_customerCheckoutButton.setGeometry(200, 500, 500, 120)

        self.Screen2_customerCheckoutButton.clicked.connect(self.screen2ChangeToScreen2_1)

        # Admin database update button
        self.Screen2_adminDatabaseUpdateButton = CustomButton(self, 1, 1, 1, 1, 1, "Update", 30, "#880015", "#ffffff", "#E30023", "#ffffff", "#4D000C", "#ffffff")
        self.Screen2_adminDatabaseUpdateButton.setGeometry(890, 500, 225, 120)

        self.Screen2_adminDatabaseUpdateButton.clicked.connect(self.screen2ChangeToScreen2_2)

        # Logout button
        self.Screen2_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_logoutButton.setGeometry(1160, 35, 105, 40)

        self.Screen2_logoutButton.clicked.connect(self.logOutCurrentUser)

    def logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        globalVariable_textInputBoxText[2] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def screen2ChangeToScreen2_1(self):
        self.stack.setCurrentIndex(4)

    def screen2ChangeToScreen2_2(self):
        self.stack.setCurrentIndex(5)



# Screen2_1 ->
class Screen2_1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website title
        self.Screen2_1_titleImage = QLabel(self)
        self.Screen2_1_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_1_wallpaper1.png")
        self.Screen2_1_titleImage.setPixmap(pixmap.scaled(
            self.Screen2_1_titleImage.width(),
            self.Screen2_1_titleImage.height()
        ))

        # Button
        # Customer checkout / Product register button
        self.Screen2_1_customerCheckoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Checkout", 25, "#880015", "#ffffff", "#E30023", "#ffffff", "#4D000C", "#ffffff")
        self.Screen2_1_customerCheckoutButton.setGeometry(279, 521, 203, 83)

        self.Screen2_1_customerCheckoutButton.clicked.connect(self.screen2_1ChangeToScreen2_1_1)

        # Register product in store button
        self.Screen2_1_registerProductInStoreDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Register", 25, "#880015", "#ffffff", "#E30023", "#ffffff", "#4D000C", "#ffffff")
        self.Screen2_1_registerProductInStoreDatabaseButton.setGeometry(821, 521, 203, 83)

        self.Screen2_1_registerProductInStoreDatabaseButton.clicked.connect(self.screen2ChangeToScreen2_1_2)

        # Logout button
        self.Screen2_1_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_1_logoutButton.setGeometry(1160, 35, 105, 40)

        self.Screen2_1_logoutButton.clicked.connect(self.logOutCurrentUser)

        # Go back to Screen 2 button
        self.Screen2_1_goBackToScreen2Button = CustomButton(self, 1, 1, 1, 1, 1, "Go back", 15, "#0000ee", "#ffffff", "#0000ff", "#ffffff", "#3F48CC", "#ffffff")
        self.Screen2_1_goBackToScreen2Button.setGeometry(1160, 85, 105, 50)

        self.Screen2_1_goBackToScreen2Button.clicked.connect(self.goBackToScreen2)

    def logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        globalVariable_textInputBoxText[2] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def goBackToScreen2(self):
        self.stack.setCurrentIndex(3)

    def screen2_1ChangeToScreen2_1_1(self):
        self.stack.setCurrentIndex(8)

    def screen2ChangeToScreen2_1_2(self):
        self.stack.setCurrentIndex(9)


# Screen2_1_1 ->
class Screen2_1_1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        self.databaseChangesMadeCount = 0

        # Image
        # Website title
        self.Screen2_1_1_titleImage = QLabel(self)
        self.Screen2_1_1_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_1_1_wallpaper1.png")
        self.Screen2_1_1_titleImage.setPixmap(pixmap.scaled(
            self.Screen2_1_1_titleImage.width(),
            self.Screen2_1_1_titleImage.height()
        ))

        # Button
        # Logout button
        self.Screen2_1_1_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_1_1_logoutButton.setGeometry(980, 6, 140, 40)

        self.Screen2_1_1_logoutButton.clicked.connect(self.Screen2_1_1_logOutCurrentUser)

        # Go back to Screen 2 button
        self.Screen2_1_1_goBackToScreen2_1Button = CustomButton(self, 1, 1, 1, 1, 1, "Go back", 15, "#0000ee", "#ffffff", "#0000ff", "#ffffff", "#3F48CC", "#ffffff")
        self.Screen2_1_1_goBackToScreen2_1Button.setGeometry(1130, 6, 160, 40)

        self.Screen2_1_1_goBackToScreen2_1Button.clicked.connect(self.Screen2_1_1_goBackToScreen2_1)

        # Add new item button
        self.Screen2_1_1_addNewItemToDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Add new item", 18, "#089900", "#ffffff", "#0ABD00", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_1_1_addNewItemToDatabaseButton.setGeometry(1018, 290, 197, 57)

        self.Screen2_1_1_addNewItemToDatabaseButton.clicked.connect(self.Screen2_1_1_addNewItemToTemporaryDatabase)

        # Delete item button
        self.Screen2_1_1_deleteItemFromDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Delete item", 18, "#AB001A", "#ffffff", "#D90021", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_1_1_deleteItemFromDatabaseButton.setGeometry(1018, 360, 197, 57)

        self.Screen2_1_1_deleteItemFromDatabaseButton.clicked.connect(self.Screen2_1_1_deleteItemFromTemporaryDatabase)

        # Checkout database button
        self.Screen2_1_1_updateDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Ckeckout", 22, "#858585", "#ffffff", "#999999", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_1_1_updateDatabaseButton.setGeometry(964, 647, 301, 67)

        self.Screen2_1_1_updateDatabaseButton.clicked.connect(self.Screen2_1_1_updateDatabase)

        # Input text box
        # Search Bar
        self.Screen2_1_1_searchBarInputBox = CustomLineEdit(self, 15, 1, 1, 1, 1, "Normal", "Search for barcode", 15, 14, 40)
        self.Screen2_1_1_searchBarInputBox.setGeometry(30, 80, 875, 45)

        self.Screen2_1_1_searchBarInputBox.textChanged.connect(self.Screen2_1_1_filter_by_barcode)

        # Add barcode field
        self.Screen2_1_1_productBarCodeInputText = CustomLineEdit(self, 16, 1, 1, 1, 1, "Normal", "Type product barcode", 13, 3, 3)
        self.Screen2_1_1_productBarCodeInputText.setGeometry(967, 125, 297, 42)

        # Add number of items to be bought by customer field
        self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText = CustomLineEdit(self, 17, 1, 1, 1, 1, "Normal", "Type number of product to buy", 13, 3, 3)
        self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText.setGeometry(967, 192, 297, 42)


        # Label
        # Error message label
        self.Screen2_1_1_errorMessageLabel = CustomLabel(self, 1, 1, 1, 1, 1, "", 12, "Red")
        self.Screen2_1_1_errorMessageLabel.setGeometry(972, 243, 300, 35)

        # Text edit
        self.infoBox = QTextEdit(self)
        self.infoBox.setGeometry(967, 437, 295, 192)
        self.infoBox.setReadOnly(True)
        self.infoBox.setFontPointSize(10)

        self.infoBox.setText(
            "************************\n"
            "**** Hemonta Sardar mall ****\n"
            "************************\n"
            "\n"
            "************************\n"
            "\n"
        )


        # 🔹 Temporary copy (deep copy)
        self.Screen2_1_1_temp_product_db = {}
        self.Screen2_1_1_temp_keysOfDictionary = list(globalVariable_productDatabase.keys())
        for i in range(0, len(self.Screen2_1_1_temp_keysOfDictionary)):
            self.Screen2_1_1_temp_product_db.update({self.Screen2_1_1_temp_keysOfDictionary[i]: [
                globalVariable_productDatabase[self.Screen2_1_1_temp_keysOfDictionary[i]][1], # Name
                globalVariable_productDatabase[self.Screen2_1_1_temp_keysOfDictionary[i]][4], # Price
                globalVariable_productDatabase[self.Screen2_1_1_temp_keysOfDictionary[i]][5], # Number of stocks
                0, # Number of pieces (to buy by customer)
                False, # To buy
                globalVariable_productDatabase[self.Screen2_1_1_temp_keysOfDictionary[i]][0]]}) # id

        print(self.Screen2_1_1_temp_keysOfDictionary)
        print(self.Screen2_1_1_temp_product_db)

        # Table
        self.table = QTableWidget(self)
        self.table.setGeometry(30, 140, 875, 588)
        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "Barcode",
            "Product name",
            "Price (per item)",
            "Number of items (to buy)",
            "Total price of item"
        ])

        self.Screen2_1_1_load_table()

        # Detect cell edit
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        #self.table.itemChanged.connect(self.Screen2_1_1_update_temp_database)

    def Screen2_1_1_updateDatabase(self):
        global globalVariable_database_tableNames

        try:
            if 0 < self.databaseChangesMadeCount:
                for temp_iiTemp in range(0, 40):
                    try:
                        temp_connectionTo_freesqldatabase = True
                        try:
                            connection = mysql.connector.connect(
                                host="sql12.freesqldatabase.com",
                                user="sql12818087",
                                password="vUtnzqHEWf",
                                database="sql12818087",
                                port=3306
                            )

                            if connection.is_connected():
                                print("🪲【FreeSQLdatabase】 Connected to MySQL")
                                cursor = connection.cursor()

                                temp_connectionTo_freesqldatabase = True

                        except Error as e:
                            print("🪲【FreeSQLdatabase】 Error:", e)

                        if temp_connectionTo_freesqldatabase == True:
                            ''' Read data from a table '''

                            cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[2]}")

                            results = cursor.fetchall()

                            for i in range(0, len(self.Screen2_1_1_temp_keysOfDictionary)):
                                for row in results:
                                    if (self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[i]][-1] == row[0]) and (self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[i]][4] == True):
                                        ''' Update data on a table '''

                                        update_query = f"""UPDATE {globalVariable_database_tableNames[2]}
                                                        SET productNumbers=%s,
                                                            productDataLastUpdateTime=%s
                                                        WHERE id=%s
                                                        """

                                        updated_values = (
                                            int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[i]][2]) - int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[i]][3]),
                                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                            int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[i]][-1])
                                        )

                                        cursor.execute(update_query, updated_values)
                                        connection.commit()
                                        print("🪲【FreeSQLdatabase】 Data updated.")

                                        break

                            print("Database updated")

                            # Go to Screen 7 -> Restart program screen
                            self.stack.setCurrentIndex(7)

                            break

                    except Error as e:
                        print("🪲【FreeSQLdatabase】 Error:", e)

        except Error as e:
            print("Error occurred", e)

        # -----------------------------

    def Screen2_1_1_load_table(self):
        try:
            self.table.setRowCount(len(self.Screen2_1_1_temp_keysOfDictionary))

            temp_string = (
                "************************\n"
                "**** Hemonta Sardar mall ****\n"
                "************************\n"
                "\n"
                "___________________________\n"
                " Receipt\n"
                "___________________________\n"
                )
            temp_totalPrice = 0

            unoccupiedRow = 0
            for row in range(0, len(self.Screen2_1_1_temp_keysOfDictionary)):

                if self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] == True:

                    # Column 0 → Barcode
                    self.table.setItem(unoccupiedRow, 0, QTableWidgetItem( str(self.Screen2_1_1_temp_keysOfDictionary[row]) ))
                    self.table.setItem(unoccupiedRow, 1, QTableWidgetItem(str(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][0] )))
                    self.table.setItem(unoccupiedRow, 2, QTableWidgetItem(str(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1] )))
                    self.table.setItem(unoccupiedRow, 3, QTableWidgetItem(f"{int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])}"))
                    try:
                        self.table.setItem(unoccupiedRow, 4, QTableWidgetItem(f"{float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1]) * float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])}"))

                        temp_totalPrice += float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1]) * float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])

                    except:
                        self.table.setItem(unoccupiedRow, 4, QTableWidgetItem(f""))


                    temp_string += f"● Item {unoccupiedRow+1}: {self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][0]} ════════ ⤫({int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])}) ───» BDT {float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1]) * float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])}\n"


                    unoccupiedRow += 1

            for row in range(unoccupiedRow, len(self.Screen2_1_1_temp_keysOfDictionary)):
                    self.table.setItem(row, 0, QTableWidgetItem(f""))
                    self.table.setItem(row, 1, QTableWidgetItem(f""))
                    self.table.setItem(row, 2, QTableWidgetItem(f""))
                    self.table.setItem(row, 3, QTableWidgetItem(f""))
                    self.table.setItem(row, 4, QTableWidgetItem(f""))

            temp_string += (f"___________________________\n"
                            f"Total: BDT {temp_totalPrice}\n"
                            f"\n"
                            f"************************\n"
                            f"Thank you for buying with\n"
                            f"Hemonta Sardar mall")

            self.infoBox.setText(temp_string)


            #self.table.resizeColumnsToContents()
            self.table.horizontalHeader().setStretchLastSection(True)

        except Error as e:
            print("Error occurred", e)

        # -----------------------------

    def Screen2_1_1_update_temp_database(self, item):
        """
        Called whenever a cell is edited.
        Updates temp_product_db only.
        """

        try:
            row = item.row()
            col = item.column()
            new_value = item.text()

            print(f"Sheet value row={row}, column={col}, new_value={new_value}")

            if self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] == True:
                print("~~~~> Ok 1")
                if col == 0:
                    # Product barcode
                    old_value = str(self.Screen2_1_1_temp_keysOfDictionary[row]).strip()
                elif 0 < col:
                    # Product name
                    if col == 1:
                        old_value = str(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][0])
                    # Product price
                    elif col == 2:
                        old_value = str(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1])
                    elif col == 3:
                        old_value = int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])


                # Barcode check
                if col == 0:
                    self.table.blockSignals(True)
                    item.setText(str(old_value))
                    self.table.blockSignals(False)

                # Product name
                elif col == 1:
                    self.table.blockSignals(True)
                    item.setText(str(old_value))
                    self.table.blockSignals(False)

                # Product price
                elif col == 2:
                    self.table.blockSignals(True)
                    item.setText(str(old_value))
                    self.table.blockSignals(False)

                # Number of items (to buy by customer)
                elif col == 3:
                    try:
                        new_value = int(new_value)

                        if int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][2]) < new_value:
                            if old_value != 0:
                                self.table.blockSignals(True)
                                item.setText(str(old_value))
                                self.table.blockSignals(False)
                            else:
                                self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3] = 0
                                self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] = False

                        elif new_value == 0:
                            self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3] = 0
                            self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] = False

                        elif new_value < 0:
                            if old_value != 0:
                                self.table.blockSignals(True)
                                item.setText(str(old_value))
                                self.table.blockSignals(False)
                            else:
                                self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3] = 0
                                self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] = False

                        elif 0 < new_value <= int(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][2]):
                            self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3] = new_value

                    except Error as e:
                        print("Error occurred", e)
                        if old_value != 0:
                            self.table.blockSignals(True)
                            item.setText(str(old_value))
                            self.table.blockSignals(False)

                        else:
                            self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3] = 0
                            self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] = False

                # Total price
                elif col == 4:
                    try:
                        item.setText(f"{float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][1]) * float(self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][3])}")
                    except:
                        pass

                '''
                barcode_item = self.table.item(row, 0)
                if not barcode_item:
                    return
    
                barcode = barcode_item.text()
    
                if barcode not in self.temp_product_db:
                    return
    
                # Column mapping
                if col == 0:
                    # Barcode changed
                    old_data = self.temp_product_db.pop(barcode)
                    self.temp_product_db[new_value] = old_data
    
                else:
                    # Update product data list
                    index = col - 1
    
                    # Convert price column back to float
                    if col == 5:
                        try:
                            new_value = float(new_value)
                        except ValueError:
                            return
    
                    self.temp_product_db[barcode][index] = new_value
                '''

                print("Temporary DB Updated:")


            elif self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] == False:
                print("~~~~> Ok Flase 1")
                self.table.blockSignals(True)
                item.setText("")
                self.table.blockSignals(False)

            self.Screen2_1_1_load_table()

        except Exception as e:
            print("Error occurred", e)

    def Screen2_1_1_filter_by_barcode(self, text):
        """
        Filters table rows by barcode.
        Only shows rows whose barcode contains the typed text.
        """
        try:
            for row in range(self.table.rowCount()):

                barcode_item = self.table.item(row, 0)

                if not barcode_item:
                    continue

                barcode = barcode_item.text()

                if text in barcode:
                    self.table.setRowHidden(row, False)
                else:
                    self.table.setRowHidden(row, True)

        except Error as e:
            print("Error occurred", e)

    def Screen2_1_1_addNewItemToTemporaryDatabase(self):
        try:
            global globalVariable_textInputBoxText

            temp_barcode                     = globalVariable_textInputBoxText[16]
            temp_numberOfItemToBuyByCustomer = globalVariable_textInputBoxText[17]

            temp_errorTick = 0
            while True:
                # Barcode check
                try:
                    if temp_barcode.strip() == "":
                        temp_errorTick = -6.1
                        break
                    else:
                        if 50 <= len(temp_barcode.strip()):
                            temp_errorTick = -6.3
                            break
                        else:
                            if temp_barcode.strip() not in self.Screen2_1_1_temp_keysOfDictionary:
                                temp_errorTick = -6.4
                                break

                except:
                    temp_errorTick = -6
                    break

                if temp_errorTick != 0:
                    break

                # Number of items to be bought by customer
                try:
                    temp_numberOfItemToBuyByCustomer = int(temp_numberOfItemToBuyByCustomer)

                    if temp_numberOfItemToBuyByCustomer < 0:
                        temp_errorTick = -12.1
                        break

                    elif temp_numberOfItemToBuyByCustomer == 0:
                        temp_errorTick = -12.2
                        break

                    elif int(self.Screen2_1_1_temp_product_db[temp_barcode.strip()][2]) < temp_numberOfItemToBuyByCustomer:
                        temp_errorTick = -12.3
                        break

                except:
                    temp_errorTick = -12
                    break

                break

            temp_errorMessage = ""
            if temp_errorTick == 0:
                temp_errorMessage = ""
            elif temp_errorTick == -6:
                temp_errorMessage = "⚠️ Check barcode again"
            elif temp_errorTick == -6.1:
                temp_errorMessage = "⚠️ Barcode is empty"
            elif temp_errorTick == -6.3:
                temp_errorMessage = "⚠️ Barcode length exceeds"
            elif temp_errorTick == -6.4:
                temp_errorMessage = "⚠️ Barcode doesn\'t exist in database"
            elif temp_errorTick == -12:
                temp_errorMessage = "⚠️ Check item numbers again"
            elif temp_errorTick == -12.1:
                temp_errorMessage = "⚠️ Item numbers can\'t be negative"
            elif temp_errorTick == -12.2:
                temp_errorMessage = "⚠️ Item numbers can\'t be zero"
            elif temp_errorTick == -12.3:
                temp_errorMessage = (f"⚠️ Not enough items available\n   Items in stock: {int(self.Screen2_1_1_temp_product_db[temp_barcode.strip()][2])}")

            self.Screen2_1_1_errorMessageLabel.update_label(temp_errorMessage)

            if temp_errorTick == 0:
                #self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] == False
                self.Screen2_1_1_productBarCodeInputText.setText("")
                self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText.setText("")

                globalVariable_textInputBoxText[16] = ""
                globalVariable_textInputBoxText[17] = ""

                if temp_barcode.strip() in self.Screen2_1_1_temp_keysOfDictionary:
                    self.Screen2_1_1_temp_product_db[temp_barcode.strip()][3] = int(temp_numberOfItemToBuyByCustomer)

                    self.Screen2_1_1_temp_product_db[temp_barcode.strip()][4] = True

                    self.databaseChangesMadeCount += 1

                    print(self.Screen2_1_1_temp_product_db)

            self.Screen2_1_1_load_table()

        except Error as e:
            print("Error occurred", e)

    def Screen2_1_1_deleteItemFromTemporaryDatabase(self):
        try:
            global globalVariable_textInputBoxText

            temp_barcode = globalVariable_textInputBoxText[16]
            temp_numberOfItemToBuyByCustomer = globalVariable_textInputBoxText[17]

            temp_errorTick = 0
            while True:
                # Barcode check
                try:
                    if temp_barcode.strip() == "":
                        temp_errorTick = -6.1
                        break
                    else:
                        if 50 <= len(temp_barcode.strip()):
                            temp_errorTick = -6.3
                            break
                        else:
                            if temp_barcode.strip() not in self.Screen2_1_1_temp_keysOfDictionary:
                                temp_errorTick = -6.4
                                break

                except:
                    temp_errorTick = -6
                    break

                if temp_errorTick != 0:
                    break

                break


            temp_errorMessage = ""
            if temp_errorTick == 0:
                temp_errorMessage = ""
            elif temp_errorTick == -6:
                temp_errorMessage = "⚠️ Check barcode again"
            elif temp_errorTick == -6.1:
                temp_errorMessage = "⚠️ Barcode is empty"
            elif temp_errorTick == -6.3:
                temp_errorMessage = "⚠️ Barcode length exceeds"
            elif temp_errorTick == -6.4:
                temp_errorMessage = "⚠️ Barcode doesn\'t exist in database"


            self.Screen2_1_1_errorMessageLabel.update_label(temp_errorMessage)

            if temp_errorTick == 0:
                # self.Screen2_1_1_temp_product_db[self.Screen2_1_1_temp_keysOfDictionary[row]][4] == False
                self.Screen2_1_1_productBarCodeInputText.setText("")
                self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText.setText("")

                globalVariable_textInputBoxText[16] = ""
                globalVariable_textInputBoxText[17] = ""

                if temp_barcode.strip() in self.Screen2_1_1_temp_keysOfDictionary:
                    self.Screen2_1_1_temp_product_db[temp_barcode.strip()][3] = 0

                    self.Screen2_1_1_temp_product_db[temp_barcode.strip()][4] = False

                    self.databaseChangesMadeCount += 1

                    print(self.Screen2_1_1_temp_product_db)

        except:
            print("Error occurred")

        self.Screen2_1_1_load_table()

    def Screen2_1_1_logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        self.Screen2_1_1_searchBarInputBox.setText("")
        self.Screen2_1_1_productBarCodeInputText.setText("")
        self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText.setText("")

        globalVariable_textInputBoxText[2] = ""
        globalVariable_textInputBoxText[4] = ""
        globalVariable_textInputBoxText[6] = ""
        globalVariable_textInputBoxText[7] = ""
        globalVariable_textInputBoxText[8] = ""
        globalVariable_textInputBoxText[9] = ""
        globalVariable_textInputBoxText[10] = ""
        globalVariable_textInputBoxText[11] = ""
        globalVariable_textInputBoxText[12] = ""
        globalVariable_textInputBoxText[13] = ""
        globalVariable_textInputBoxText[14] = ""
        globalVariable_textInputBoxText[15] = ""
        globalVariable_textInputBoxText[16] = ""
        globalVariable_textInputBoxText[17] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def Screen2_1_1_goBackToScreen2_1(self):
        global globalVariable_textInputBoxText

        self.Screen2_1_1_searchBarInputBox.setText("")
        self.Screen2_1_1_productBarCodeInputText.setText("")
        self.Screen2_1_1_numberOfItemsToBuyByCustomerInputText.setText("")

        globalVariable_textInputBoxText[15] = ""
        globalVariable_textInputBoxText[16] = ""
        globalVariable_textInputBoxText[17] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(4)



# Screen2_1_2 ->
class Screen2_1_2(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        self.databaseChangesMadeCount = 0

        # Image
        # Website title
        self.Screen2_1_2_titleImage = QLabel(self)
        self.Screen2_1_2_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_1_2_wallpaper1.png")
        self.Screen2_1_2_titleImage.setPixmap(pixmap.scaled(
            self.Screen2_1_2_titleImage.width(),
            self.Screen2_1_2_titleImage.height()
        ))

        # Button
        # Logout button
        self.Screen2_1_2_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_1_2_logoutButton.setGeometry(980, 6, 140, 40)

        self.Screen2_1_2_logoutButton.clicked.connect(self.Screen2_1_2_logOutCurrentUser)

        # Go back to Screen 2 button
        self.Screen2_1_2_goBackToScreen2_1Button = CustomButton(self, 1, 1, 1, 1, 1, "Go back", 15, "#0000ee", "#ffffff", "#0000ff", "#ffffff", "#3F48CC", "#ffffff")
        self.Screen2_1_2_goBackToScreen2_1Button.setGeometry(1130, 6, 160, 40)

        self.Screen2_1_2_goBackToScreen2_1Button.clicked.connect(self.Screen2_1_2_goBackToScreen2_1)

        # Add new item button
        self.Screen2_1_2_addNewItemToDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Add new item", 18, "#089900", "#ffffff", "#0ABD00", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_1_2_addNewItemToDatabaseButton.setGeometry(1018, 264, 197, 57)

        self.Screen2_1_2_addNewItemToDatabaseButton.clicked.connect(self.Screen2_1_2_addNewItemToTemporaryDatabase)

        # Update database button
        self.Screen2_1_2_updateDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Update", 22, "#858585", "#ffffff", "#999999", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_1_2_updateDatabaseButton.setGeometry(964, 647, 301, 67)

        self.Screen2_1_2_updateDatabaseButton.clicked.connect(self.Screen2_1_2_updateDatabase)

        # Input text box
        # Search Bar
        self.Screen2_1_2_searchBarInputBox = CustomLineEdit(self, 12, 1, 1, 1, 1, "Normal", "Search for barcode", 15, 14, 40)
        self.Screen2_1_2_searchBarInputBox.setGeometry(30, 80, 875, 45)

        self.Screen2_1_2_searchBarInputBox.textChanged.connect(self.Screen2_1_2_filter_by_barcode)

        # Add barcode field
        self.Screen2_1_2_productBarCodeInputText = CustomLineEdit(self, 13, 1, 1, 1, 1, "Normal", "Type product bar code", 13, 3, 3)
        self.Screen2_1_2_productBarCodeInputText.setGeometry(967, 125, 297, 42)

        # Add Item in stocks field
        self.Screen2_1_2_itemInStocksInputText = CustomLineEdit(self, 14, 1, 1, 1, 1, "Normal", "Type number of items to add in stock", 13, 3, 3)
        self.Screen2_1_2_itemInStocksInputText.setGeometry(967, 192, 297, 42)

        # Label
        # Error message label
        self.Screen2_1_2_errorMessageLabel = CustomLabel(self, 1, 1, 1, 1, 1, "", 12, "Red")
        self.Screen2_1_2_errorMessageLabel.setGeometry(972, 232, 300, 30)

        # 🔹 Temporary copy (deep copy)
        self.Screen2_1_2_temp_product_db = {}
        self.Screen2_1_2_temp_keysOfDictionary = list(globalVariable_productDatabase.keys())
        for i in range(0, len(self.Screen2_1_2_temp_keysOfDictionary)):
            self.Screen2_1_2_temp_product_db.update({self.Screen2_1_2_temp_keysOfDictionary[i]: [
                globalVariable_productDatabase[self.Screen2_1_2_temp_keysOfDictionary[i]][5],
                globalVariable_productDatabase[self.Screen2_1_2_temp_keysOfDictionary[i]][0]]})

        # Table
        self.table = QTableWidget(self)
        self.table.setGeometry(30, 140, 875, 588)
        self.table.setColumnCount(2)

        self.table.setHorizontalHeaderLabels([
            "Barcode",
            "Item in stocks"
        ])

        self.Screen2_1_2_load_table()

        # Detect cell edit
        self.table.itemChanged.connect(self.Screen2_1_2_update_temp_database)

    def Screen2_1_2_updateDatabase(self):
        global globalVariable_database_tableNames

        try:
            if 0 < self.databaseChangesMadeCount:
                for temp_iiTemp in range(0, 40):
                    try:
                        temp_connectionTo_freesqldatabase = True
                        try:
                            connection = mysql.connector.connect(
                                host="sql12.freesqldatabase.com",
                                user="sql12818087",
                                password="vUtnzqHEWf",
                                database="sql12818087",
                                port=3306
                            )

                            if connection.is_connected():
                                print("🪲【FreeSQLdatabase】 Connected to MySQL")
                                cursor = connection.cursor()

                                temp_connectionTo_freesqldatabase = True

                        except Error as e:
                            print("🪲【FreeSQLdatabase】 Error:", e)

                        if temp_connectionTo_freesqldatabase == True:
                            ''' Read data from a table '''

                            cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[2]}")

                            results = cursor.fetchall()

                            for i in range(0, len(self.Screen2_1_2_temp_keysOfDictionary)):
                                for row in results:
                                    if self.Screen2_1_2_temp_product_db[self.Screen2_1_2_temp_keysOfDictionary[i]][-1] == row[0]:
                                        ''' Update data on a table '''

                                        update_query = f"""UPDATE {globalVariable_database_tableNames[2]}
                                                SET productNumbers=%s,
                                                    productDataLastUpdateTime=%s
                                                WHERE id=%s
                                                """

                                        updated_values = (
                                            int(self.Screen2_1_2_temp_product_db[self.Screen2_1_2_temp_keysOfDictionary[i]][0]),
                                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                            int(self.Screen2_1_2_temp_product_db[self.Screen2_1_2_temp_keysOfDictionary[i]][-1])
                                        )

                                        cursor.execute(update_query, updated_values)
                                        connection.commit()
                                        print("🪲【FreeSQLdatabase】 Data updated.")

                                        break

                            print("Database updated")

                            # Go to Screen 7 -> Restart program screen
                            self.stack.setCurrentIndex(7)

                            break

                    except Error as e:
                        print("🪲【FreeSQLdatabase】 Error:", e)

        except Error as e:
            print("Error occurred", e)

    # -----------------------------
    def Screen2_1_2_load_table(self):
        try:
            self.table.setRowCount(len(self.Screen2_1_2_temp_product_db))

            for row, (barcode, data) in enumerate(self.Screen2_1_2_temp_product_db.items()):

                # Column 0 → Barcode
                self.table.setItem(row, 0, QTableWidgetItem(barcode))

                # Columns 1-6 → product data
                for col in range(0, 2):
                    self.table.setItem(row, col + 1, QTableWidgetItem(str(data[col])))

            #self.table.resizeColumnsToContents()
            self.table.horizontalHeader().setStretchLastSection(True)

        except Error as e:
            print("Error occurred", e)

    # -----------------------------
    def Screen2_1_2_update_temp_database(self, item):
        """
        Called whenever a cell is edited.
        Updates temp_product_db only.
        """

        try:

            row = item.row()
            col = item.column()
            new_value = item.text()

            print(f"Sheet value row={row}, column={col}, new_value={new_value}")

            if col == 0:
                # Product barcode
                old_value = str(self.Screen2_1_2_temp_keysOfDictionary[row]).strip()
            elif 0 < col:
                # Items in stocks
                if col == 1:
                    old_value = self.Screen2_1_2_temp_product_db[self.Screen2_1_2_temp_keysOfDictionary[row]][0]
                    old_value = int(str(old_value))


            # Barcode check
            if col == 0:
                item.setText(f"{old_value}")

            # Items in stock
            elif col == 1:
                item.setText(f"{old_value}")

            '''
            barcode_item = self.table.item(row, 0)
            if not barcode_item:
                return

            barcode = barcode_item.text()

            if barcode not in self.temp_product_db:
                return

            # Column mapping
            if col == 0:
                # Barcode changed
                old_data = self.temp_product_db.pop(barcode)
                self.temp_product_db[new_value] = old_data

            else:
                # Update product data list
                index = col - 1

                # Convert price column back to float
                if col == 5:
                    try:
                        new_value = float(new_value)
                    except ValueError:
                        return

                self.temp_product_db[barcode][index] = new_value
            '''

            print("Temporary DB Updated:")
            print(self.Screen2_1_2_temp_product_db)

        except Error as e:
            print("Error occurred", e)

    def Screen2_1_2_filter_by_barcode(self, text):
        """
        Filters table rows by barcode.
        Only shows rows whose barcode contains the typed text.
        """
        try:
            for row in range(self.table.rowCount()):

                barcode_item = self.table.item(row, 0)

                if not barcode_item:
                    continue

                barcode = barcode_item.text()

                if text in barcode:
                    self.table.setRowHidden(row, False)
                else:
                    self.table.setRowHidden(row, True)

        except Error as e:
            print("Error occurred", e)

    def Screen2_1_2_addNewItemToTemporaryDatabase(self):
        try:
            global globalVariable_textInputBoxText

            temp_barcode = globalVariable_textInputBoxText[13]
            temp_itemInStocks = globalVariable_textInputBoxText[14]

            temp_errorTick = 0
            while True:
                # Barcode check
                try:
                    if temp_barcode.strip() == "":
                        temp_errorTick = -6.1
                        break
                    else:
                        if 50 <= len(temp_barcode.strip()):
                            temp_errorTick = -6.3
                            break

                except:
                    temp_errorTick = -6
                    break

                if temp_errorTick != 0:
                    break


                # Item in stocks
                try:
                    temp_itemInStocks = int(temp_itemInStocks)

                    if temp_itemInStocks < 0:
                        temp_errorTick = -11.1
                        break
                    elif temp_itemInStocks == 0:
                        temp_errorTick = -11.2
                        break

                except:
                    temp_errorTick = -11
                    break

                break

            temp_errorMessage = ""
            if temp_errorTick == 0:
                temp_errorMessage = ""
            elif temp_errorTick == -6:
                temp_errorMessage = "⚠️ Check barcode again"
            elif temp_errorTick == -6.1:
                temp_errorMessage = "⚠️ Barcode is empty"
            elif temp_errorTick == -6.3:
                temp_errorMessage = "⚠️ Barcode length exceeds"
            elif temp_errorTick == -11:
                temp_errorMessage = "⚠️ Check item numbers again"
            elif temp_errorTick == -11.1:
                temp_errorMessage = "⚠️ Item numbers can't be negative"
            elif temp_errorTick == -11.2:
                temp_errorMessage = "⚠️ Item numbers can't be zero"

            self.Screen2_1_2_errorMessageLabel.update_label(temp_errorMessage)

            if temp_errorTick == 0:
                self.Screen2_1_2_productBarCodeInputText.setText("")
                self.Screen2_1_2_itemInStocksInputText.setText("")

                globalVariable_textInputBoxText[13] = ""
                globalVariable_textInputBoxText[14] = ""

                if temp_barcode.strip() in self.Screen2_1_2_temp_keysOfDictionary:
                    self.Screen2_1_2_temp_product_db[temp_barcode.strip()][0] += int(temp_itemInStocks)
                    self.databaseChangesMadeCount += 1

                    print(self.Screen2_1_2_temp_product_db)

                    self.Screen2_1_2_load_table()

        except Error as e:
            print("Error occurred", e)

    def Screen2_1_2_logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        self.Screen2_1_2_searchBarInputBox.setText("")
        self.Screen2_1_2_productBarCodeInputText.setText("")
        self.Screen2_1_2_itemInStocksInputText.setText("")

        globalVariable_textInputBoxText[2] = ""
        globalVariable_textInputBoxText[4] = ""
        globalVariable_textInputBoxText[6] = ""
        globalVariable_textInputBoxText[7] = ""
        globalVariable_textInputBoxText[8] = ""
        globalVariable_textInputBoxText[9] = ""
        globalVariable_textInputBoxText[10] = ""
        globalVariable_textInputBoxText[11] = ""
        globalVariable_textInputBoxText[12] = ""
        globalVariable_textInputBoxText[13] = ""
        globalVariable_textInputBoxText[14] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def Screen2_1_2_goBackToScreen2_1(self):
        global globalVariable_textInputBoxText

        self.Screen2_1_2_searchBarInputBox.setText("")
        self.Screen2_1_2_productBarCodeInputText.setText("")
        self.Screen2_1_2_itemInStocksInputText.setText("")

        globalVariable_textInputBoxText[12] = ""
        globalVariable_textInputBoxText[13] = ""
        globalVariable_textInputBoxText[14] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(4)



# Screen2_2 -> Admin login page
class Screen2_2(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website title
        self.Screen2_2_wallpaperImage = QLabel(self)
        self.Screen2_2_wallpaperImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_2_wallpaper1.png")
        self.Screen2_2_wallpaperImage.setPixmap(pixmap.scaled(
            self.Screen2_2_wallpaperImage.width(),
            self.Screen2_2_wallpaperImage.height()
        ))

        # Input text box
        # Username/Email field
        self.Screen2_2_usernameOrEmailInputBox = CustomLineEdit(self, 3, 1, 1, 1, 1, "Normal", "Type your Username", 15, 14, 40)
        self.Screen2_2_usernameOrEmailInputBox.setGeometry(480, 380, 350, 60)
        # Password field
        self.Screen2_2_PasswordInputBox = CustomLineEdit(self, 4, 1, 1, 1, 1, "Password", "Type your Password", 15, 14, 40)
        self.Screen2_2_PasswordInputBox.setGeometry(480, 450, 350, 60)

        # Label
        # Error message label
        self.Screen2_2_errorMessageLabel = CustomLabel(self, 1, 1, 1, 1, 1, "", 13, "Red")
        self.Screen2_2_errorMessageLabel.setGeometry(533, 505, 300, 40)

        # Button
        # Login button
        self.Screen2_2_loginButton = CustomButton(self, 1, 1, 1, 1, 1, "Login", 20, "green", "#ffffff", "blue", "#ffffff", "#880015", "#ffffff")
        self.Screen2_2_loginButton.setGeometry(555, 545, 200, 60)

        self.Screen2_2_loginButton.clicked.connect(self.screen2_2_connectToFreeSQLdatabase)

        # Logout button
        self.Screen2_2_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_2_logoutButton.setGeometry(1160, 35, 105, 40)

        self.Screen2_2_logoutButton.clicked.connect(self.logOutCurrentUser)

        # Go back to Screen 2 button
        self.Screen2_2_goBackToScreen2Button = CustomButton(self, 1, 1, 1, 1, 1, "Go back", 15, "#0000ee", "#ffffff", "#0000ff", "#ffffff", "#3F48CC", "#ffffff")
        self.Screen2_2_goBackToScreen2Button.setGeometry(1160, 85, 105, 50)

        self.Screen2_2_goBackToScreen2Button.clicked.connect(self.goBackToScreen2)

        # Connecting sign
        self.Screen2_2_connectingSignImage = QLabel(self)
        self.Screen2_2_connectingSignImage.setGeometry(10, 10, 190, 100)

        pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1a.png")
        self.Screen2_2_connectingSignImage.setPixmap(pixmap.scaled(
            self.Screen2_2_connectingSignImage.width(),
            self.Screen2_2_connectingSignImage.height()
        ))

    def screen2_2_connectToFreeSQLdatabase(self):
        global globalVariable_database_tableNames, globalVariable_productDatabase, globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        # Change sing to waiting sign for the code block to finish
        pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1b.png")
        self.Screen2_2_connectingSignImage.setPixmap(
            pixmap.scaled(self.Screen2_2_connectingSignImage.width(), self.Screen2_2_connectingSignImage.height())
        )
        QApplication.processEvents()

        try:
            connectionTo_freesqldatabase = False

            ''' Connecting to https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

            try:
                connection = mysql.connector.connect(
                    host="sql12.freesqldatabase.com",
                    user="sql12818087",
                    password="vUtnzqHEWf",
                    database="sql12818087",
                    port=3306
                )

                if connection.is_connected():
                    print("🪲【FreeSQLdatabase】 Connected to MySQL")
                    cursor = connection.cursor()

                    connectionTo_freesqldatabase = True

            except Error as e:
                print("🪲【FreeSQLdatabase】 Error:", e)

                pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1a.png")
                self.Screen2_2_connectingSignImage.setPixmap(
                    pixmap.scaled(self.Screen2_2_connectingSignImage.width(), self.Screen2_2_connectingSignImage.height())
                )
                QApplication.processEvents()

            ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

            if connectionTo_freesqldatabase == True:
                ''' Read data from a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

                cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[0]}")

                results = cursor.fetchall()

                print(f"        {results}\n")

                temp_tick = False
                tempList_currentUserData = ()
                for row in results:
                    if (row[1] == globalVariable_textInputBoxText[3].strip()):
                        if (row[2] == globalVariable_textInputBoxText[4]):
                            print(f"Successfully logged in (username: {globalVariable_textInputBoxText[3].strip()})")
                            tempList_currentUserData = list(row)

                            temp_tick = True
                            break

                if temp_tick == False:
                    print("Wrong Username/Email or Password")
                    self.Screen2_2_errorMessageLabel.update_label("Username or Password is wrong")

                    pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1a.png")
                    self.Screen2_2_connectingSignImage.setPixmap(
                        pixmap.scaled(self.Screen2_2_connectingSignImage.width(),
                                      self.Screen2_2_connectingSignImage.height())
                    )
                    QApplication.processEvents()

                elif temp_tick == True:
                    self.Screen2_2_errorMessageLabel.update_label("")

                ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''



                if temp_tick == True:
                    ''' Closing connection with https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''
                    print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

                    cursor.close()
                    connection.close()

                    print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")
                    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

                    self.Screen2_2_usernameOrEmailInputBox.setText("")
                    self.Screen2_2_PasswordInputBox.setText("")

                    globalVariable_textInputBoxText[3] = ""
                    globalVariable_textInputBoxText[4] = ""

                    pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1a.png")
                    self.Screen2_2_connectingSignImage.setPixmap(
                        pixmap.scaled(self.Screen2_2_connectingSignImage.width(),
                                      self.Screen2_2_connectingSignImage.height())
                    )
                    QApplication.processEvents()

                    # Go to Screen2_2_1 -> Admin data update page
                    self.stack.setCurrentIndex(6)
                else:
                    ''' Closing connection with https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''
                    print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

                    cursor.close()
                    connection.close()

                    print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")
                    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

        except:
            print("🪲【FreeSQLdatabase】 Error occurred")

            pixmap = QPixmap("Assets//Signs//Screen2_2_connectingSign_1a.png")
            self.Screen2_2_connectingSignImage.setPixmap(
                pixmap.scaled(self.Screen2_2_connectingSignImage.width(), self.Screen2_2_connectingSignImage.height())
            )
            QApplication.processEvents()

    def logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        self.Screen2_2_usernameOrEmailInputBox.setText("")
        self.Screen2_2_PasswordInputBox.setText("")

        globalVariable_textInputBoxText[2] = ""
        globalVariable_textInputBoxText[3] = ""
        globalVariable_textInputBoxText[4] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def goBackToScreen2(self):
        global globalVariable_textInputBoxText

        self.Screen2_2_usernameOrEmailInputBox.setText("")
        self.Screen2_2_PasswordInputBox.setText("")

        globalVariable_textInputBoxText[3] = ""
        globalVariable_textInputBoxText[4] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(3)



# Screen2_2_1 -> Admin data update page
class Screen2_2_1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        self.databaseChangesMadeCount = 0

        # Image
        # Website title
        self.Screen2_2_1_titleImage = QLabel(self)
        self.Screen2_2_1_titleImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_2_1_wallpaper1.png")
        self.Screen2_2_1_titleImage.setPixmap(pixmap.scaled(
            self.Screen2_2_1_titleImage.width(),
            self.Screen2_2_1_titleImage.height()
        ))

        # Button
        # Logout button
        self.Screen2_2_1_logoutButton = CustomButton(self, 1, 1, 1, 1, 1, "Logout", 15, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen2_2_1_logoutButton.setGeometry(980, 6, 140, 40)

        self.Screen2_2_1_logoutButton.clicked.connect(self.logOutCurrentUser)

        # Go back to Screen 2 button
        self.Screen2_2_1_goBackToScreen2_2Button = CustomButton(self, 1, 1, 1, 1, 1, "Go back", 15, "#0000ee", "#ffffff", "#0000ff", "#ffffff", "#3F48CC", "#ffffff")
        self.Screen2_2_1_goBackToScreen2_2Button.setGeometry(1130, 6, 160, 40)

        self.Screen2_2_1_goBackToScreen2_2Button.clicked.connect(self.goBackToScreen2_2)

        # Add new item button
        self.Screen2_2_1_addNewItemToDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Add new item", 18, "#089900", "#ffffff", "#0ABD00", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_2_1_addNewItemToDatabaseButton.setGeometry(1018, 456, 197, 57)

        self.Screen2_2_1_addNewItemToDatabaseButton.clicked.connect(self.addNewItemToTemporaryDatabase)

        # Update database button
        self.Screen2_2_1_updateDatabaseButton = CustomButton(self, 1, 1, 1, 1, 1, "Update", 22, "#858585", "#ffffff", "#999999", "#ffffff", "#000B87", "#ffffff")
        self.Screen2_2_1_updateDatabaseButton.setGeometry(964, 647, 301, 67)

        self.Screen2_2_1_updateDatabaseButton.clicked.connect(self.updateDatabase)


        # Input text box
        # Search Bar
        self.Screen2_2_1_searchBarInputBox = CustomLineEdit(self, 5, 1, 1, 1, 1, "Normal", "Search for barcode", 15, 14, 40)
        self.Screen2_2_1_searchBarInputBox.setGeometry(30, 80, 875, 45)

        self.Screen2_2_1_searchBarInputBox.textChanged.connect(self.filter_by_barcode)

        # Add barcode field
        self.Screen2_2_1_productBarCodeInputText = CustomLineEdit(self, 6, 1, 1, 1, 1, "Normal", "Type product bar code", 12, 3, 3)
        self.Screen2_2_1_productBarCodeInputText.setGeometry(967, 125, 297, 35)

        # Add product name field
        self.Screen2_2_1_productNameInputText = CustomLineEdit(self, 7, 1, 1, 1, 1, "Normal", "Type product name", 12, 3, 3)
        self.Screen2_2_1_productNameInputText.setGeometry(967, 180, 297, 35)

        # Add product brand name field
        self.Screen2_2_1_productBrandNameInputText = CustomLineEdit(self, 8, 1, 1, 1, 1, "Normal", "Type product brand name", 12, 3, 3)
        self.Screen2_2_1_productBrandNameInputText.setGeometry(967, 235, 297, 35)

        # Add SKU field
        self.Screen2_2_1_productSKUInputText = CustomLineEdit(self, 9, 1, 1, 1, 1, "Normal", "Type SKU", 12, 3, 3)
        self.Screen2_2_1_productSKUInputText.setGeometry(967, 290, 297, 35)

        # Add price field
        self.Screen2_2_1_productPriceInputText = CustomLineEdit(self, 10, 1, 1, 1, 1, "Normal", "Type price", 12, 3, 3)
        self.Screen2_2_1_productPriceInputText.setGeometry(967, 345, 297, 35)

        # Add Item in stocks field
        self.Screen2_2_1_itemInStocksInputText = CustomLineEdit(self, 11, 1, 1, 1, 1, "Normal", "Type number of item in stocks", 12, 3, 3)
        self.Screen2_2_1_itemInStocksInputText.setGeometry(967, 400, 297, 35)


        # Label
        # Error message label
        self.Screen2_2_1_errorMessageLabel = CustomLabel(self, 1, 1, 1, 1, 1, "", 12, "Red")
        self.Screen2_2_1_errorMessageLabel.setGeometry(972, 511, 300, 30)


        # 🔹 Temporary copy (deep copy)
        self.temp_product_db = {}
        self.temp_keysOfDictionary = list(globalVariable_productDatabase.keys())
        for i in range(0, len(self.temp_keysOfDictionary)):
            self.temp_product_db.update({self.temp_keysOfDictionary[i]: [ globalVariable_productDatabase[self.temp_keysOfDictionary[i]][1], globalVariable_productDatabase[self.temp_keysOfDictionary[i]][2], globalVariable_productDatabase[self.temp_keysOfDictionary[i]][3], globalVariable_productDatabase[self.temp_keysOfDictionary[i]][4], globalVariable_productDatabase[self.temp_keysOfDictionary[i]][5], globalVariable_productDatabase[self.temp_keysOfDictionary[i]][0] ]})


        # Table
        self.table = QTableWidget(self)
        self.table.setGeometry(30, 140, 875, 588)
        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "Barcode",
            "Product Name",
            "Brand",
            "SKU",
            "Price (BDT)",
            "Item in stocks"
        ])

        self.load_table()

        # Detect cell edit
        self.table.itemChanged.connect(self.update_temp_database)


    # -----------------------------
    def load_table(self):
        try:
            self.table.setRowCount(len(self.temp_keysOfDictionary))
            print(self.temp_keysOfDictionary)
            for row in range(0, len(self.temp_keysOfDictionary)):

                # Column 0 → Barcode
                self.table.setItem(row, 0, QTableWidgetItem(self.temp_keysOfDictionary[row]))
                self.table.setItem(row, 1, QTableWidgetItem(str(self.temp_product_db[self.temp_keysOfDictionary[row]][0])))
                self.table.setItem(row, 2, QTableWidgetItem(str(self.temp_product_db[self.temp_keysOfDictionary[row]][1])))
                self.table.setItem(row, 3, QTableWidgetItem(str(self.temp_product_db[self.temp_keysOfDictionary[row]][2])))
                self.table.setItem(row, 4, QTableWidgetItem(str(self.temp_product_db[self.temp_keysOfDictionary[row]][3])))
                self.table.setItem(row, 5, QTableWidgetItem(str(self.temp_product_db[self.temp_keysOfDictionary[row]][4])))

            #self.table.resizeColumnsToContents()
            self.table.horizontalHeader().setStretchLastSection(True)

        except Error as e:
            print("Error occurred", e)

    def updateDatabase(self):
        global globalVariable_database_tableNames

        if 0 < self.databaseChangesMadeCount:
            for temp_iiTemp in range(0, 40):
                try:
                    temp_connectionTo_freesqldatabase = True
                    try:
                        connection = mysql.connector.connect(
                            host="sql12.freesqldatabase.com",
                            user="sql12818087",
                            password="vUtnzqHEWf",
                            database="sql12818087",
                            port=3306
                        )

                        if connection.is_connected():
                            print("🪲【FreeSQLdatabase】 Connected to MySQL")
                            cursor = connection.cursor()

                            temp_connectionTo_freesqldatabase = True

                    except Error as e:
                        print("🪲【FreeSQLdatabase】 Error:", e)


                    if temp_connectionTo_freesqldatabase == True:
                        ''' Read data from a table '''

                        cursor.execute(f"SELECT * FROM {globalVariable_database_tableNames[2]}")

                        results = cursor.fetchall()

                        for i in range(0, len(self.temp_keysOfDictionary)):
                            for row in results:
                                if -1 < self.temp_product_db[self.temp_keysOfDictionary[i]][-1]:
                                    if self.temp_product_db[self.temp_keysOfDictionary[i]][-1] == row[0]:
                                        ''' Update data on a table '''

                                        print(self.temp_product_db[self.temp_keysOfDictionary[i]])
                                        update_query = f"""UPDATE {globalVariable_database_tableNames[2]}
                                            SET productCode=%s,
                                                productCategoryName=%s,
                                                productBrandName=%s,
                                                productSKU=%s,
                                                productPrice=%s,
                                                productNumbers=%s,
                                                productDataLastUpdateTime=%s
                                            WHERE id=%s
                                            """

                                        updated_values = (
                                            f"{self.temp_keysOfDictionary[i]}",
                                            f"{self.temp_product_db[self.temp_keysOfDictionary[i]][0]}",
                                            f"{self.temp_product_db[self.temp_keysOfDictionary[i]][1]}",
                                            f"{self.temp_product_db[self.temp_keysOfDictionary[i]][2]}",
                                            float(self.temp_product_db[self.temp_keysOfDictionary[i]][3]),
                                            int(self.temp_product_db[self.temp_keysOfDictionary[i]][4]),
                                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                            int(self.temp_product_db[self.temp_keysOfDictionary[i]][-1])
                                        )

                                        cursor.execute(update_query, updated_values)
                                        connection.commit()
                                        print("🪲【FreeSQLdatabase】 Data updated.")

                                        break

                                elif self.temp_product_db[self.temp_keysOfDictionary[i]][-1] == -1:
                                    ''' Inserting data into table '''
                                    insert_query = f"""
                                        INSERT INTO {globalVariable_database_tableNames[2]}
                                        (productCode, productCategoryName, productBrandName, productSKU, productPrice, productNumbers, productDataLastUpdateTime)
                                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                                        """

                                    values = (
                                        f"{self.temp_keysOfDictionary[i]}",
                                        f"{self.temp_product_db[self.temp_keysOfDictionary[i]][0]}",
                                        f"{self.temp_product_db[self.temp_keysOfDictionary[i]][1]}",
                                        f"{self.temp_product_db[self.temp_keysOfDictionary[i]][2]}",
                                        float(self.temp_product_db[self.temp_keysOfDictionary[i]][3]),
                                        int(self.temp_product_db[self.temp_keysOfDictionary[i]][4]),
                                        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                                    )

                                    cursor.execute(insert_query, values)
                                    connection.commit()
                                    print("🪲【FreeSQLdatabase】 Data inserted.")

                                    break

                        print("Database updated")

                        # Go to Screen 7 -> Restart program screen
                        self.stack.setCurrentIndex(7)

                        break

                except Error as e:
                    print("🪲【FreeSQLdatabase】 Error:", e)

    # -----------------------------
    def update_temp_database(self, item):
        """
        Called whenever a cell is edited.
        Updates temp_product_db only.
        """

        try:

            row = item.row()
            col = item.column()
            new_value = item.text()

            print(f"Sheet value row={row}, column={col}, new_value={new_value}")

            if col == 0:
                # Product barcode
                old_value = str(self.temp_keysOfDictionary[row]).strip()
            elif 0 < col:
                # Product name
                if col == 1:
                    old_value = self.temp_product_db[self.temp_keysOfDictionary[row]][0]
                    old_value = str(old_value).strip()
                # Product brand name
                elif col == 2:
                    old_value = self.temp_product_db[self.temp_keysOfDictionary[row]][1]
                    old_value = str(old_value).strip()
                # SKU
                elif col == 3:
                    old_value = self.temp_product_db[self.temp_keysOfDictionary[row]][2]
                    old_value = str(old_value).strip()
                # Price (BDT)
                elif col == 4:
                    old_value = self.temp_product_db[self.temp_keysOfDictionary[row]][3]
                    old_value = float(str(old_value))
                # Items in stocks
                elif col == 5:
                    old_value = self.temp_product_db[self.temp_keysOfDictionary[row]][4]
                    old_value = int(str(old_value))

            # Barcode check
            if col == 0:
                new_value = str(new_value).strip()

                temp_tick = False
                for i in range(0, len(self.temp_keysOfDictionary)):
                    if i == row:
                        pass
                    else:
                        if new_value == self.temp_keysOfDictionary[i]:
                            item.setText(f"{old_value}")

                            temp_tick = True
                            break

                if temp_tick == False:
                    temp_poppedDictionaryValuesValue   = (self.temp_product_db).pop(old_value)

                    self.temp_keysOfDictionary[row] = new_value

                    self.temp_product_db[new_value] = temp_poppedDictionaryValuesValue

                    self.databaseChangesMadeCount += 1

            # Product name check
            elif col == 1:
                new_value = str(new_value).strip()

                if len(new_value) == 0:
                    item.setText(f"{old_value}")

                elif 0 < len(new_value) < 100:
                    self.temp_product_db[self.temp_keysOfDictionary[row]][0] = new_value

                    self.databaseChangesMadeCount += 1

                elif 100 <= len(new_value):
                    item.setText(f"{old_value}")

            # Product brand name check
            elif col == 2:
                new_value = str(new_value).strip()

                if len(new_value) == 0:
                    item.setText(f"{old_value}")

                elif 0 < len(new_value) < 100:
                    self.temp_product_db[self.temp_keysOfDictionary[row]][1] = new_value

                    self.databaseChangesMadeCount += 1

                elif 100 <= len(new_value):
                    item.setText(f"{old_value}")

            # Product SKU
            elif col == 3:
                new_value = str(new_value).strip()

                if len(new_value) == 0:
                    item.setText(f"{old_value}")

                elif 0 < len(new_value) < 30:
                    self.temp_product_db[self.temp_keysOfDictionary[row]][2] = new_value

                    self.databaseChangesMadeCount += 1

                elif 30 <= len(new_value):
                    item.setText(f"{old_value}")

            # Product price
            elif col == 4:
                try:
                    new_value =str(new_value).strip()

                    if new_value == "":
                        item.setText(f"{old_value}")
                    else:
                        try:
                            new_value = float(new_value)

                            if new_value <= 0:
                                item.setText(f"{old_value}")
                            else:
                                self.temp_product_db[self.temp_keysOfDictionary[row]][3] = new_value

                                self.databaseChangesMadeCount += 1
                        except:
                            item.setText(f"{old_value}")

                except Error as e:
                    print("Error occurred", e)

            # Items in stock
            elif col == 5:
                try:
                    new_value = str(new_value).strip()

                    if new_value == "":
                        item.setText(f"{old_value}")
                    else:
                        try:
                            new_value = int(new_value)

                            if new_value < 0:
                                item.setText(f"{old_value}")
                            else:
                                self.temp_product_db[self.temp_keysOfDictionary[row]][4] = new_value

                                self.databaseChangesMadeCount += 1
                        except:
                            item.setText(f"{old_value}")

                except Error as e:
                    print("Error occurred", e)

            '''
            barcode_item = self.table.item(row, 0)
            if not barcode_item:
                return
    
            barcode = barcode_item.text()
    
            if barcode not in self.temp_product_db:
                return
    
            # Column mapping
            if col == 0:
                # Barcode changed
                old_data = self.temp_product_db.pop(barcode)
                self.temp_product_db[new_value] = old_data
    
            else:
                # Update product data list
                index = col - 1
    
                # Convert price column back to float
                if col == 5:
                    try:
                        new_value = float(new_value)
                    except ValueError:
                        return
    
                self.temp_product_db[barcode][index] = new_value
            '''

            print("Temporary DB Updated:")
            print(self.temp_product_db)

        except Error as e:
            print("Error occurred", e)

    def filter_by_barcode(self, text):
        """
        Filters table rows by barcode.
        Only shows rows whose barcode contains the typed text.
        """

        for row in range(self.table.rowCount()):

            barcode_item = self.table.item(row, 0)

            if not barcode_item:
                continue

            barcode = barcode_item.text()

            if text in barcode:
                self.table.setRowHidden(row, False)
            else:
                self.table.setRowHidden(row, True)

    def addNewItemToTemporaryDatabase(self):
        global globalVariable_textInputBoxText

        temp_barcode          = globalVariable_textInputBoxText[6]
        temp_productName      = globalVariable_textInputBoxText[7]
        temp_productBrandName = globalVariable_textInputBoxText[8]
        temp_SKU              = globalVariable_textInputBoxText[9]
        temp_price            = globalVariable_textInputBoxText[10]
        temp_itemInStocks     = globalVariable_textInputBoxText[11]

        temp_errorTick = 0
        while True:
            # Barcode check
            try:
                if temp_barcode.strip() == "":
                    temp_errorTick = -6.1
                    break
                else:
                    if temp_barcode.strip() in self.temp_keysOfDictionary:
                        temp_errorTick = -6.2
                        break
                    elif 50 <= len(temp_barcode.strip()):
                        temp_errorTick = -6.3
                        break

            except:
                temp_errorTick = -6
                break


            if temp_errorTick != 0:
                break

            # Product name
            try:
                if temp_productName.strip() == "":
                    temp_errorTick = -7.1
                    break
                elif 100 <= len(temp_productName.strip()):
                    temp_errorTick = -7.2
                    break

            except:
                temp_errorTick = -7
                break


            if temp_errorTick != 0:
                break

            # Product brand name
            try:
                if temp_productBrandName.strip() == "":
                    temp_errorTick = -8.1
                    break
                elif 100 <= len(temp_productBrandName.strip()):
                    temp_errorTick = -8.2
                    break

            except:
                temp_errorTick = -8
                break


            if temp_errorTick != 0:
                break

            # SKU
            try:
                if temp_SKU.strip() == "":
                    temp_errorTick = -9.1
                    break
                elif 30 <= len(temp_SKU.strip()):
                    temp_errorTick = -9.2
                    break

            except:
                temp_errorTick = -9
                break


            if temp_errorTick != 0:
                break

            # Product price
            try:
                temp_price = float(temp_price)

                if temp_price <= 0:
                    temp_errorTick = -10.1
                    break

            except:
                temp_errorTick = -10
                break


            if temp_errorTick != 0:
                break

            # Item in stocks
            try:
                temp_itemInStocks = int(temp_itemInStocks)

                if temp_itemInStocks < 0:
                    temp_errorTick = -11.1
                    break

            except:
                temp_errorTick = -11
                break

            break

        temp_errorMessage = ""
        if temp_errorTick == 0: temp_errorMessage = ""
        elif temp_errorTick == -6: temp_errorMessage = "⚠️ Check barcode again"
        elif temp_errorTick == -6.1: temp_errorMessage = "⚠️ Barcode is empty"
        elif temp_errorTick == -6.2: temp_errorMessage = "⚠️ Barcode already exists"
        elif temp_errorTick == -6.3: temp_errorMessage = "⚠️ Barcode length exceeds"
        elif temp_errorTick == -7: temp_errorMessage = "⚠️ Check product name again"
        elif temp_errorTick == -7.1: temp_errorMessage = "⚠️ Product name is empty"
        elif temp_errorTick == -7.2: temp_errorMessage = "⚠️ Product name length exceeds"
        elif temp_errorTick == -8: temp_errorMessage = "⚠️ Check brand name again"
        elif temp_errorTick == -8.1: temp_errorMessage = "⚠️ Brand name is empty"
        elif temp_errorTick == -8.2: temp_errorMessage = "⚠️ Brand name length exceeds"
        elif temp_errorTick == -9: temp_errorMessage = "⚠️ Check SKU again"
        elif temp_errorTick == -9.1: temp_errorMessage = "⚠️ SKU name is empty"
        elif temp_errorTick == -9.2: temp_errorMessage = "⚠️ SKU length exceeds"
        elif temp_errorTick == -10: temp_errorMessage = "⚠️ Check price again"
        elif temp_errorTick == -10.1: temp_errorMessage = "⚠️ Price can't be negative"
        elif temp_errorTick == -11: temp_errorMessage = "⚠️ Check item numbers again"
        elif temp_errorTick == -11.1: temp_errorMessage = "⚠️ Item numbers can't be negative"

        self.Screen2_2_1_errorMessageLabel.update_label(temp_errorMessage)

        if temp_errorTick == 0:
            self.Screen2_2_1_productBarCodeInputText.setText("")
            self.Screen2_2_1_productNameInputText.setText("")
            self.Screen2_2_1_productBrandNameInputText.setText("")
            self.Screen2_2_1_productSKUInputText.setText("")
            self.Screen2_2_1_productPriceInputText.setText("")
            self.Screen2_2_1_itemInStocksInputText.setText("")


            globalVariable_textInputBoxText[6] = ""
            globalVariable_textInputBoxText[7] = ""
            globalVariable_textInputBoxText[8] = ""
            globalVariable_textInputBoxText[9] = ""
            globalVariable_textInputBoxText[10] = ""
            globalVariable_textInputBoxText[11] = ""

            self.temp_product_db.update({ temp_barcode.strip() : [ temp_productName.strip(), temp_productBrandName.strip(), temp_SKU.strip(), float(temp_price), int(temp_itemInStocks), -1 ] })
            self.temp_keysOfDictionary.append(temp_barcode.strip())

            self.databaseChangesMadeCount += 1

            self.load_table()



    def logOutCurrentUser(self):
        global globalVariable_textInputBoxText, globalVariable_userLoggedInState, globalVariable_currentUserData

        self.Screen2_2_1_searchBarInputBox.setText("")
        self.Screen2_2_1_productBarCodeInputText.setText("")
        self.Screen2_2_1_productNameInputText.setText("")
        self.Screen2_2_1_productBrandNameInputText.setText("")
        self.Screen2_2_1_productSKUInputText.setText("")
        self.Screen2_2_1_productPriceInputText.setText("")

        globalVariable_textInputBoxText[2] = ""
        globalVariable_textInputBoxText[4] = ""
        globalVariable_textInputBoxText[6] = ""
        globalVariable_textInputBoxText[7] = ""
        globalVariable_textInputBoxText[8] = ""
        globalVariable_textInputBoxText[9] = ""
        globalVariable_textInputBoxText[10] = ""
        globalVariable_userLoggedInState = False
        globalVariable_currentUserData["id"] = "-1"
        globalVariable_currentUserData["password"] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(2)

    def goBackToScreen2_2(self):
        global globalVariable_textInputBoxText

        self.Screen2_2_1_searchBarInputBox.setText("")
        self.Screen2_2_1_productBarCodeInputText.setText("")
        self.Screen2_2_1_productNameInputText.setText("")
        self.Screen2_2_1_productBrandNameInputText.setText("")
        self.Screen2_2_1_productSKUInputText.setText("")
        self.Screen2_2_1_productPriceInputText.setText("")

        globalVariable_textInputBoxText[4] = ""
        globalVariable_textInputBoxText[5] = ""
        globalVariable_textInputBoxText[6] = ""
        globalVariable_textInputBoxText[7] = ""
        globalVariable_textInputBoxText[8] = ""
        globalVariable_textInputBoxText[9] = ""
        globalVariable_textInputBoxText[10] = ""

        # Go to Screen 1 -> Login page
        self.stack.setCurrentIndex(5)



class Screen2_2_1_1(QWidget):
    def __init__(self, stack):
        super().__init__()

        self.stack = stack

        # Image
        # Website background
        self.Screen0_wallpaperImage = QLabel(self)
        self.Screen0_wallpaperImage.setGeometry(0, 0, 1300, 750)

        pixmap = QPixmap("Assets//Background//Screen2_2_1_1_restartTheProgramWallpaper1.png")
        self.Screen0_wallpaperImage.setPixmap(pixmap.scaled(
            self.Screen0_wallpaperImage.width(),
            self.Screen0_wallpaperImage.height()
        ))

        # Button
        # Restart button
        self.Screen0_1_quitApplicationButton = CustomButton(self, 1, 1, 1, 1, 1, "Restart the program", 23, "#ee0000", "#ffffff", "#ff0000", "#ffffff", "#aa1122", "#ffffff")
        self.Screen0_1_quitApplicationButton.setGeometry(486, 553, 325, 106)

        self.Screen0_1_quitApplicationButton.clicked.connect(self.restartApplication)

    def restartApplication(self):
        os.startfile(sys.argv[0])
        time.sleep(2)
        QApplication.quit()



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        ''' Initialize basic settings '''
        # Set window title
        self.setWindowTitle("Hemonta Sardar mall")
        # Set fixed window size (800x600)
        self.setFixedSize(1300, 750)
        # Set window position (x=10, y=10)
        self.move(10, 10)
        # Set window icon (make sure the file exists in same directory)
        self.setWindowIcon(QIcon("Assets\\Icon\\icon.ico"))  # or "icon.png"

        ''' Screen changing '''
        self.stack = QStackedWidget()

        self.screen0       = Screen0(self.stack)                                                # 0
        self.screen0_1     = Screen0_1(self.stack)                                              # 1
        self.screen1       = Screen1(self.stack)                                                # 2
        self.screen2       = Screen2(self.stack)                                                # 3
        self.screen2_1     = Screen2_1(self.stack)                                              # 4
        self.screen2_2     = Screen2_2(self.stack)                                              # 5
        self.screen2_2_1   = Screen2_2_1(self.stack)                                            # 6
        self.screen2_2_1_1 = Screen2_2_1_1(self.stack)                                          # 7
        self.screen2_1_1   = Screen2_1_1(self.stack)                                            # 8
        self.screen2_1_2   = Screen2_1_2(self.stack)                                            # 9

        self.stack.addWidget(self.screen0)
        self.stack.addWidget(self.screen0_1)
        self.stack.addWidget(self.screen1)
        self.stack.addWidget(self.screen2)
        self.stack.addWidget(self.screen2_1)
        self.stack.addWidget(self.screen2_2)
        self.stack.addWidget(self.screen2_2_1)
        self.stack.addWidget(self.screen2_2_1_1)
        self.stack.addWidget(self.screen2_1_1)
        self.stack.addWidget(self.screen2_1_2)
        self.setCentralWidget(self.stack)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())





