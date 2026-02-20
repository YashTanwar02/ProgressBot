from app import app, db
from models import Goal, Course, MCQ, TestResult, Feedback

def init_db():
    with app.app_context():
        # Create all database tables
        db.create_all()
        print("Database tables created successfully")

if __name__ == '__main__':
    init_db()
