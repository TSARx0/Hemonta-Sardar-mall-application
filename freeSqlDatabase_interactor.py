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
    cursor.execute("""CREATE TABLE IF NOT EXISTS example_table (
        id INT AUTO_INCREMENT PRIMARY KEY,
        full_name VARCHAR(100),
        username CHAR(20),
        bio TEXT,
        age INT,
        salary DECIMAL(10,2),
        rating FLOAT,
        is_active BOOLEAN,
        birth_date DATE,
        login_time TIME,
        created_at DATETIME,
        last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        role ENUM('admin', 'user', 'guest')
    )
    """)

    connection.commit()

    print("🪲【FreeSQLdatabase】 Table created.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Inserting data into table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''
    insert_query = """
    INSERT INTO example_table
    (full_name, username, bio, age, salary, rating, is_active, birth_date, login_time, created_at, role)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        "John Doe",
        "john123",
        "Software developer",
        25,
        55000.75,
        4.5,
        True,
        "2000-05-15",
        "14:30:00",
        "2026-02-23 14:30:00",
        "admin"
    )

    cursor.execute(insert_query, values)
    connection.commit()

    print("🪲【FreeSQLdatabase】 Data inserted.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Read data from a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    cursor.execute("SELECT * FROM example_table")

    results = cursor.fetchall()

    print(f"        {results}\n")

    for row in results:
        if row[0] == 2:
            print(f"        {type(row)} -> {row}")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Update data on a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    update_query = """
    UPDATE example_table
    SET full_name=%s,
        username=%s,
        bio=%s,
        age=%s,
        salary=%s,
        rating=%s,
        is_active=%s,
        birth_date=%s,
        login_time=%s,
        created_at=%s,
        role=%s
    WHERE id=%s
    """

    updated_values = (
        "Jane Smith",
        "jane456",
        "Data Scientist",
        28,
        72000.00,
        4.9,
        False,
        "1998-08-20",
        "09:00:00",
        "2026-02-23 09:00:00",
        "user",
        1
    )

    cursor.execute(update_query, updated_values)
    connection.commit()

    print("🪲【FreeSQLdatabase】 Data updated.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''

    ''' Update data of a specific value on a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    update_query = """
    UPDATE example_table
    SET age = %s
    WHERE id = %s
    """

    updated_values = (
        3000,
        2
    )

    cursor.execute(update_query, updated_values)
    connection.commit()

    print("🪲【FreeSQLdatabase】 Data updated for a specific value.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    ''' Delete data on a table vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    delete_query = "DELETE FROM example_table WHERE id=%s"

    temp_delete_query_value = (1,)

    cursor.execute(delete_query, temp_delete_query_value)
    connection.commit()

    print("🪲【FreeSQLdatabase】 Data deleted.")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''


    input("🐞 Press enter to exit the program...")


    ''' Closing connection with https://www.freesqldatabase.com vvvvvvvvvvvvvvvvvvvvvvvvvvvvv '''

    print("🪲【FreeSQLdatabase】 Ending connection with https://www.freesqldatabase.com")

    cursor.close()
    connection.close()

    print("🪲【FreeSQLdatabase】 Connection with https://www.freesqldatabase.com is ended")

    ''' ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ '''
















