# 🌟 ProgressBot

ProgressBot is a Flask-based web application designed to help users manage their goals, courses, and tests while providing a smart AI chat assistant powered by the Gemini API.

---

# 🎥 Project Demo

https://github.com/YashTanwar02/ProgressBot/blob/main/ProgressBot.mp4

---

# 🚀 Features

- 📊 Dashboard to manage goals, courses, and test results
- 🎯 Goal Management System
- 📚 Course Management with MCQs
- 📝 Test Taking and Result Tracking
- 🤖 Live AI Chat Assistant using Gemini API
- 💾 PostgreSQL Database Integration
- 🎨 Responsive UI with Tailwind CSS

---

# 🛠️ Technologies Used

## Backend
- Flask
- Flask-Cors
- Flask-SQLAlchemy
- PostgreSQL

## Frontend
- HTML
- CSS
- Tailwind CSS
- JavaScript

## AI Integration
- Google Generative AI (Gemini API)

---

# ⚙️ Setup Instructions

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/YashTanwar02/ProgressBot.git
cd ProgressBot
```

---

# 🔧 Create Virtual Environment (Optional but Recommended)

## Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🗄️ Initialize the Database

```bash
python init_db.py
```

---

# 🌱 Seed the Database

```bash
python seed_db.py
```

---

# ▶️ Run the Application

```bash
python app.py
```

---

# 🌐 Access the Application

Open your browser and visit:

```bash
http://127.0.0.1:5000
```

---

# 📖 Usage

- Navigate through the sidebar to access features
- Add and manage goals easily
- Create courses with MCQs
- Take tests and monitor performance
- Use the AI chat assistant for guidance and support

---

# 📂 Project Structure

```bash
ProgressBot/
│
├── app.py
├── init_db.py
├── seed_db.py
├── requirements.txt
├── ProgressBot.mp4
│
├── templates/
├── static/
│
└── README.md
```

---

# 🎯 Future Improvements

- 🔐 User Authentication
- 📈 Progress Analytics Dashboard
- 🤖 AI-Based Study Recommendations
- ☁️ Deployment Support
