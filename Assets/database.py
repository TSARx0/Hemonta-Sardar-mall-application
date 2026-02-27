import mysql.connector
from mysql.connector import Error

connectionTo_freesqldatabase = False

''' Connecting to https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

try:
    connection = mysql.connector.connect(
        host="sql5.freesqldatabase.com",
        user="sql5817404",
        password="sdUcPx1JPS",
        database="sql5817404",
        port=3306
    )

    if connection.is_connected():
        print("🪲【FreeSQLdatabase】 Connected to MySQL")
        cursor = connection.cursor()

        connectionTo_freesqldatabase = True

except Error as e:
    print("🪲【FreeSQLdatabase】 Error:", e)

''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

if connectionTo_freesqldatabase == True:

    ''' Creating a new table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''
    cursor.execute("""CREATE TABLE IF NOT EXISTS HemontaSardarMallProductsTable (
        id INT AUTO_INCREMENT PRIMARY KEY,
        code VARCHAR(50),
        price FLOAT,
        updated_time DATETIME
    )
    """)

    connection.commit()

    print("🪲【FreeSQLdatabase】 Table created.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Inserting data into table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''
    insert_query = """
    INSERT INTO HemontaSardarMallProductsTable
    (code, price, updated_time)
    VALUES (%s, %s, %s)
    """

    values = (
        "@Sardar00001",
        12.12,
        "2026-02-23 14:30:00"
    )

    cursor.execute(insert_query, values)
    connection.commit()

    print("🪲【FreeSQLdatabase】 Data inserted.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Read data from a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    cursor.execute("SELECT * FROM HemontaSardarMallProductsTable")

    results = cursor.fetchall()

    print(f"        {results}\n")

    for row in results:
        if row[0] == 2:
            print(f"        {type(row)} -> {row}")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    input("🐞 Press enter to exit the program...")


    ''' Closing connection with https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

    cursor.close()
    connection.close()

    print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''
















