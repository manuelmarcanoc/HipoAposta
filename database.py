import sqlite3
import os

DB_NAME = "crm.db"

def get_connection():
    """Returns a connection to the SQLite database"""
    # Ensure we are connecting to the db in the same directory as main.py usually
    # For this implementation, we'll use a relative path which works if run from HipoApostaCRM root
    return sqlite3.connect(DB_NAME)
