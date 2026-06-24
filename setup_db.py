from app import app, db
from app import models


def setup_database():
    #Create database tables and insert initial sample data
    db.create_all()

    ### To add sample data
    ### Use checks before inserting so duplicates are not created

    print("Database setup completed successfully.")


if __name__ == "__main__":
    with app.app_context():
        setup_database()