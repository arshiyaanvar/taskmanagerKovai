# 📝 TaskManager 

## 📌 Overview
TaskManager is a simple and intuitive task management web application built using Streamlit. It allows users to create, manage, and track tasks with priority levels in a clean and structured interface.

---

## 🚀 Features

- 🔐 Simulated Google Authentication (email-based login)
- ➕ Create tasks with priority levels:
  - High 🔴
  - Medium 🟠
  - Low 🟡
- 📋 View tasks sorted by priority (High → Medium → Low)
- 🔄 Update task status:
  - Planned
  - In Progress
  - Complete
- ✅ Completed tasks are shown in green with strikethrough
- 🗑️ Delete tasks with confirmation
- 💬 Persistent success messages for better user experience
- 👤 User-specific task management using session state

---

## 🖥️ Live Demo

👉 (Add your Streamlit deployment link here)

---

## ⚙️ Setup Instructions

### 1. Clone the repository
git clone https://github.com/arshiyaanvar/taskmanagerKovai.git  
cd taskmanagerKovai  

### 2. Create virtual environment
python -m venv venv  
venv\Scripts\activate  

### 3. Install dependencies
pip install streamlit  

### 4. Run the application
streamlit run app.py  

---

## 🧠 Assumptions

- Google Authentication is simulated using email input
- Each email is treated as a unique user
- Tasks are stored locally in a JSON file
- No external database is used due to time constraints

---

## ⚠️ Limitations

- No real Google OAuth integration
- No cloud database (uses local JSON storage)
- No task deadlines or reminders
- No multi-device synchronization

---

## 🤖 AI Usage

AI tools were used to assist with:
- Structuring the application
- Improving UI/UX
- Debugging and refining logic

All features were tested manually, and implementation decisions were made considering the 3-hour time constraint.

---

## 📌 Notes

This project was built as part of a time-bound technical assessment. The focus was on:
- Completing all required features
- Maintaining a clean and simple UI
- Ensuring stable and working functionality

---

## 👩‍💻 Author

Arshiya A  
B.Tech AI & Data Science
