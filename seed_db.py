from app import app, db
from models import Goal, Course, MCQ, TestResult, Feedback

def seed_db():
    with app.app_context():
        # Clear existing data
        db.session.query(Goal).delete()
        db.session.query(Course).delete()
        db.session.query(MCQ).delete()
        db.session.query(TestResult).delete()
        db.session.query(Feedback).delete()
        
        # Sample goals
        goals = [
            Goal(title="Learn Python", description="Master Python programming in 3 months"),
            Goal(title="Build Web Applications", description="Create 3 Flask web apps"),
            Goal(title="Data Science Fundamentals", description="Learn basic data analysis with Python")
        ]
        
        # Sample courses
        courses = [
            Course(title="Python Basics", description="Introduction to Python programming"),
            Course(title="Web Development with Flask", description="Building web applications using Flask"),
            Course(title="Data Analysis with Pandas", description="Introduction to data analysis")
        ]
        
        # Sample MCQs for Python Basics
        python_mcqs = [
            MCQ(
                course_id=1,
                question="Which of these is a Python data type?",
                option_a="List",
                option_b="Dictionary",
                option_c="Tuple",
                option_d="All of the above",
                correct_option="D"
            ),
            MCQ(
                course_id=1,
                question="What does 'print()' do in Python?",
                option_a="Reads user input",
                option_b="Displays output",
                option_c="Creates a file",
                option_d="None of the above",
                correct_option="B"
            )
        ]
        
        # Sample MCQs for Web Development
        web_mcqs = [
            MCQ(
                course_id=2,
                question="What is Flask primarily used for?",
                option_a="Frontend development",
                option_b="Backend web development",
                option_c="Mobile app development",
                option_d="Data analysis",
                correct_option="B"
            ),
            MCQ(
                course_id=2,
                question="Which decorator is used for Flask routes?",
                option_a="@app.get",
                option_b="@app.route",
                option_c="@app.endpoint",
                option_d="@app.url",
                correct_option="B"
            )
        ]
        
        # Sample test results
        test_results = [
            TestResult(
                course_id=1,
                course_title="Python Basics",
                score=8,
                total=10
            )
        ]
        
        # Sample feedback
        feedback = [
            Feedback(content="Great learning platform, but could use more advanced courses")
        ]
        
        # Add all data to session
        db.session.add_all(goals + courses + python_mcqs + web_mcqs + test_results + feedback)
        db.session.commit()
        
        print("Database seeded with:")
        print(f"- {len(goals)} goals")
        print(f"- {len(courses)} courses") 
        print(f"- {len(python_mcqs + web_mcqs)} MCQs")
        print(f"- {len(test_results)} test results")
        print(f"- {len(feedback)} feedback entries")

if __name__ == '__main__':
    seed_db()
