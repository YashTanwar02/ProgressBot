from flask import Flask, render_template, request, redirect, jsonify, send_file
import google.generativeai as genai
from models import db, Goal, Course, MCQ, TestResult, Feedback
from reportlab.pdfgen import canvas
from io import BytesIO

# Configure Gemini API
MODEL_NAME = "gemini-1.5-pro"
API_KEY = "............"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = '.........'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# --------------------- Dashboard -------------------------

@app.route('/')
@app.route('/dashboard')
def dashboard_view():
    goals = Goal.query.all()
    courses = Course.query.all()
    tests = TestResult.query.all()
    feedbacks = Feedback.query.all()
    return render_template('dashboard.html', goals=goals, courses=courses, tests=tests, feedbacks=feedbacks)

# --------------------- Goals -----------------------------

@app.route('/goals')
def goals_view():
    goals = Goal.query.all()
    return render_template('dashboard.html', goals=goals)

@app.route('/goal', methods=['POST'])
def add_goal():
    title = request.form['title']
    description = request.form.get('description', '')
    db.session.add(Goal(title=title, description=description))
    db.session.commit()
    return redirect('/goals')

@app.route('/goal/delete/<int:id>')
def delete_goal(id):
    db.session.delete(Goal.query.get(id))
    db.session.commit()
    return redirect('/goals')

@app.route('/get_all_goals', methods=['GET'])
def get_all_goals():
    goals = Goal.query.all()
    goal_list = [{'id': g.id, 'title': g.title} for g in goals]
    return jsonify({'goals': goal_list})

@app.route('/get_goal_description/<int:goal_id>', methods=['GET'])
def get_goal_description(goal_id):
    goal = Goal.query.get(goal_id)
    if goal:
        return jsonify({'description': goal.description})
    return jsonify({'error': 'Goal not found'}), 404

# --------------------- Courses ----------------------------

@app.route('/courses')
def courses_view():
    courses = Course.query.all()
    return render_template('dashboard.html', courses=courses)

@app.route('/course', methods=['POST'])
def add_course():
    title = request.form['title']
    description = request.form['description']
    db.session.add(Course(title=title, description=description))
    db.session.commit()
    return redirect('/dashboard')

@app.route('/course/<int:id>/add_mcq', methods=['GET', 'POST'])
def add_mcq(id):
    course = Course.query.get(id)
    if request.method == 'POST':
        mcq = MCQ(
            course_id=id,
            question=request.form['question'],
            option_a=request.form['option_a'],
            option_b=request.form['option_b'],
            option_c=request.form['option_c'],
            option_d=request.form['option_d'],
            correct_option=request.form['correct_option'].upper()
        )
        db.session.add(mcq)
        db.session.commit()
        return redirect('/courses')
    return render_template('add_mcq.html', course=course)

# --------------------- Tests -----------------------------

@app.route('/tests')
def tests_view():
    tests = TestResult.query.all()
    return render_template('tests.html', tests=tests)

@app.route('/test/<int:course_id>', methods=['GET', 'POST'])
def take_test(course_id):
    course = Course.query.get(course_id)
    mcqs = MCQ.query.filter_by(course_id=course_id).all()
    if request.method == 'POST':
        score = 0
        for mcq in mcqs:
            selected = request.form.get(str(mcq.id))
            if selected and selected.upper() == mcq.correct_option:
                score += 1
        result = TestResult(course_id=course_id, course_title=course.title, score=score, total=len(mcqs))
        db.session.add(result)
        db.session.commit()
        return redirect('/tests')
    return render_template('test.html', course=course, mcqs=mcqs)

@app.route('/submit_test', methods=['POST'])
def submit_test():
    data = request.form
    course_id = int(data.get('course_id'))
    course = Course.query.get(course_id)
    questions = MCQ.query.filter_by(course_id=course_id).all()

    score = 0
    total = len(questions)

    for q in questions:
        user_answer = data.get(f'question_{q.id}')
        if user_answer and user_answer.upper() == q.correct_option:
            score += 1

    result = TestResult(course_id=course_id, course_title=course.title, score=score, total=total)
    db.session.add(result)
    db.session.commit()

    return render_template('test_result.html', score=score, total=total)

@app.route('/get_test_progress')
def get_test_progress():
    results = TestResult.query.all()
    total_correct = sum([r.score for r in results])
    total_questions = sum([r.total for r in results])
    total_wrong = total_questions - total_correct
    return jsonify({
        'total_attempted': total_questions,
        'total_correct': total_correct,
        'total_wrong': total_wrong
    })

# --------------------- Motivation ----------------------------

@app.route('/motivation')
def get_motivation():
    category = request.args.get('cat', 'success')
    quotes = {
        "success": [
            "Success is not final, failure is not fatal: It is the courage to continue that counts.",
            "Success usually comes to those who are too busy to be looking for it."
        ],
        "business": [
            "Opportunities don't happen. You create them.",
            "Success in business requires training, discipline and hard work."
        ],
        "coding": [
            "Talk is cheap. Show me the code. – Linus Torvalds",
            "Programs must be written for people to read."
        ]
    }
    return jsonify(quotes=quotes.get(category, []))

# --------------------- Feedbacks ----------------------------

@app.route('/feedbacks')
def feedbacks_view():
    feedbacks = Feedback.query.all()
    return render_template('dashboard.html', feedbacks=feedbacks)

@app.route('/feedback', methods=['POST'])
def add_feedback():
    content = request.form['content']
    db.session.add(Feedback(content=content))
    db.session.commit()
    return redirect('/dashboard')

@app.route('/feedback/delete/<int:id>')
def delete_feedback(id):
    db.session.delete(Feedback.query.get(id))
    db.session.commit()
    return redirect('/dashboard')

# --------------------- Export to PDF ----------------------------

@app.route('/export/pdf')
def export_pdf():
    buffer = BytesIO()
    p = canvas.Canvas(buffer)
    p.setFont("Helvetica", 12)
    p.drawString(100, 800, "Progress Report")
    y = 760
    for result in TestResult.query.all():
        line = f"{result.course_title}: {result.score}/{result.total}"
        p.drawString(100, y, line)
        y -= 20
    p.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="progress.pdf", mimetype='application/pdf')

# --------------------- Chat -----------------------------

@app.route('/chat', methods=['GET'])
def chat_view():
    return render_template('chat.html')

@app.route('/chat', methods=['POST'])
def chat_response():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    try:
        response = model.generate_content(user_message)
        return jsonify({'response': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --------------------- Run App -----------------------------

if __name__ == '__main__':
    app.run(debug=True)
