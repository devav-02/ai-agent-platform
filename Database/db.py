import sqlite3
def initialize_database():

    conn = sqlite3.connect(
        "Database/gym.db"
    )

    cursor = conn.cursor()
  
    cursor.execute("""        
    CREATE TABLE IF NOT EXISTS members (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        phone TEXT UNIQUE,

        membership_plan TEXT,
        
        booking_date TEXT,
        
        booking_time TEXT

    )
    """)
 
    cursor.execute("""      
    CREATE TABLE IF NOT EXISTS trial_bookings (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        phone TEXT,

        booking_date TEXT,
        
        booking_time TEXT

    )
    """)
 
    cursor.execute("""    
    CREATE TABLE IF NOT EXISTS class_registrations (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        member_name TEXT,

        class_name TEXT

    )
    """)

    conn.commit()

    conn.close()

    print("Database Initialized Successfully")
    
    

# HERE IAM ADDINF THE MEMBER FOR THE NEW COMMERS IN MY GYM
def add_member(
    name,
    phone,
    membership_plan,
):

    conn = sqlite3.connect(
        "Database/gym.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO members
        (
            name,
            phone,
            membership_plan
        )
        VALUES (?, ?, ?)
        """,
        (
            name,
            phone,
            membership_plan,
        )
    )

    conn.commit()

    conn.close()

    print("Member Added Successfully")



# THIS IS THE FUNCTION FOR PRINTING THE NAMEOF THE MEMBBER WICH I ADD PREVIOSULY
def get_all_members():

    conn = sqlite3.connect(
        "Database/gym.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM members"
    )

    members = cursor.fetchall()

    conn.close()

    return members



import sqlite3

# HERE USER WILL ADD THE DETALES AND DETALES AUTOMATICALLY SAVE IN THE DATABASE
def book_trial(
    name,
    phone,
    booking_date,
    booking_time
):

    conn = sqlite3.connect(
        "Database/gym.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO trial_bookings
        (
            name,
            phone,
            booking_date,
            booking_time
        )

        VALUES (?, ?, ?, ?)
        """,
        (
            name,
            phone,
            booking_date,
            booking_time
        )
    )

    conn.commit()
    conn.close()

    return "Trial Booked Successfully"


def get_all_trials():

    conn = sqlite3.connect(
        "Database/gym.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM trial_bookings
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows