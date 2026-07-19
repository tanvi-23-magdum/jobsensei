# 💼 JobSensei - AI Career Navigator

An AI-powered Career Guidance System developed using **Python, Streamlit, MySQL, and Google Gemini AI**. The application helps students and job seekers analyze their skills, find suitable jobs, receive course recommendations, analyze resumes, and get AI-powered career guidance.

---

# 📌 Project Overview

JobSensei is designed to simplify the career planning process by providing intelligent recommendations based on user skills and interests. The system integrates AI, database management, and data visualization to deliver a complete career guidance platform.

---

# 🎯 Objectives

- Help users discover suitable job opportunities.
- Identify skill gaps and recommend improvements.
- Provide learning resources and courses.
- Analyze uploaded resumes.
- Offer AI-powered career guidance using Google Gemini.
- Display job insights through interactive dashboards.

---

# ✨ Features

- 🏠 Home Page
- 🔐 User Registration
- 🔑 User Login & Logout
- 📊 Skill Gap Analysis
- 💼 Job Recommendation
- 📚 Course Recommendation
- 🎥 YouTube Learning Resources
- 📄 Resume Analyzer
- 📈 Interactive Dashboard
- 🤖 AI Career Assistant (Google Gemini)

---

# 🛠 Technologies Used

## Frontend
- Streamlit
- HTML
- CSS

## Backend
- Python

## Database
- MySQL

## Libraries
- Pandas
- MySQL Connector
- PDFPlumber
- Bcrypt
- Google Generative AI

---

# 📂 Project Structure

```
Jobsensei/
│── app.py
│── auth.py
│── db.py
│── gemini_chat.py
│── requirements.txt
│── README.md
│── assets/
│    └── style.css
│── images/
│── Dataset/
```

---

# ⚙️ Installation

### Step 1

Clone or download the project.

### Step 2

Install required libraries.

```bash
pip install -r requirements.txt
```

### Step 3

Configure MySQL database.

- Create the database.
- Import the dataset.
- Update database credentials in `db.py`.

### Step 4

Add your Google Gemini API Key inside `gemini_chat.py`.

### Step 5

Run the application.

```bash
streamlit run app.py
```

---

# 🖥️ Modules

### 🏠 Home
Displays an overview of the JobSensei platform.

### 🔐 Login & Registration
Allows users to create an account and securely log in.

### 📊 Skill Gap Analysis
Identifies missing skills based on user input.

### 💼 Job Recommendation
Displays job opportunities from the MySQL database.

### 📚 Course Recommendation
Suggests courses to improve required skills.

### 🎥 YouTube Tutorials
Provides learning resources through YouTube.

### 📄 Resume Analyzer
Extracts information from uploaded resumes.

### 📈 Dashboard
Displays job-related insights and statistics.

### 🤖 AI Career Assistant
Uses Google Gemini AI to answer career-related questions.

---

# 📸 Screenshots

Add screenshots of:

- Home Page
- Login Page
- Registration Page
- Skill Analysis
- Job Recommendation
- Dashboard
- Resume Analyzer
- AI Career Assistant

---

# 🚀 Future Enhancements

- Resume-based job matching
- Email notifications
- Company recommendations
- Advanced AI interview preparation
- User profile management
- Online deployment
- Admin dashboard

---

# 👩‍💻 Developer

**Tanvi Magdum**

Final Year B.Tech Project

---

# 📜 License

This project is developed for educational and academic purposes.