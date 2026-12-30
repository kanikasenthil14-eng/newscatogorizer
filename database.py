"""
database.py - MySQL connection and CRUD operations for Crime Data Collection System
Requires: pip install mysql-connector-python
"""

import mysql.connector

# -- Database connection --------------------------------------------------------

def get_connection():
    """Return a new MySQL connection."""
    return mysql.connector.connect(
        host="localhost",
        user="root",          # replace with your MySQL username
        password="",          # replace with your MySQL password
        database="crime_db"
    )

# -- CRUD Operations ------------------------------------------------------------

def insert_crime(type, location, date, time, description):
    """Insert a new crime record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO crimes (type, location, date, time, description) VALUES (%s, %s, %s, %s, %s)",
        (type, location, date, time, description)
    )
    conn.commit()
    conn.close()


def get_all_crimes():
    """Fetch all crime records."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM crimes")
    crimes = cursor.fetchall()
    conn.close()
    return crimes


def update_crime(crime_id, type, location, date, time, description):
    """Update a crime record by crime_id."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE crimes SET type=%s, location=%s, date=%s, time=%s, description=%s WHERE crime_id=%s",
        (type, location, date, time, description, crime_id)
    )
    conn.commit()
    conn.close()


def delete_crime(crime_id):
    """Delete a crime record by crime_id."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM crimes WHERE crime_id=%s", (crime_id,))
    conn.commit()
    conn.close()

# -- Search Operations ----------------------------------------------------------

def search_by_id(crime_id):
    """Search crime by crime_id."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM crimes WHERE crime_id=%s", (crime_id,))
    result = cursor.fetchall()
    conn.close()
    return result


def search_by_type(type):
    """Search crimes by type (partial match)."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM crimes WHERE type LIKE %s", (f"%{type}%",))
    result = cursor.fetchall()
    conn.close()
    return result


def search_by_location(location):
    """Search crimes by location (partial match)."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM crimes WHERE location LIKE %s", (f"%{location}%",))
    result = cursor.fetchall()
    conn.close()
    return result
