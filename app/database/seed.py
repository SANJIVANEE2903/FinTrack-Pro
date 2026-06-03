from app.database.schema import create_tables

def initialize_database():
    create_tables()
    print("Database initialized successfully.")