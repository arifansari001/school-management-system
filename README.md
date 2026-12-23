# school-management-system
🎓 EduCore SMS — School Management System

EduCore SMS is a modern, full-featured School Management System that combines clean Python Object-Oriented Programming (OOP) with an interactive, Streamlit-inspired web dashboard. Built to demonstrate practical software architecture, data persistence, and responsive UI design, EduCore SMS streamlines student enrollment, faculty onboarding, and academic grade management in one cohesive workspace.

✨ Key Features

Analytics Dashboard: Real-time KPI cards displaying total students, faculty count, overall class average, and recorded subject grades—paired with dynamic progress-bar visualizations and a Top Performers leaderboard.

Dedicated Teacher's Dashboard: Allows faculty members to switch between teacher workspaces, monitor subject-specific metrics (graded, class average, pending), browse the Faculty Roster, and enter or update student marks inline.

Role-Based Registration with Validation: Mirrors the Python backend's Person.validate_email() method and enforces unique Roll Numbers for students and unique Employee IDs for teachers to prevent duplicate records.

Grade Management & Student Profiles: Record subject marks with instant GPA recalculation, and click any student to inspect a detailed subject-by-subject breakdown modal.

Searchable Directory: Filter students and teachers effortlessly by name, Roll No, Employee ID, or subject.

Live JSON Persistence: Includes a built-in school_data.json inspector that mirrors the Python backend's key-value database structure, with one-click copy support and localStorage synchronization for seamless demos.

🛠️ Architecture & Tech Stack

The core logic is structured around an abstract base class (Person) using Python's abc module, enforcing a consistent blueprint across the Students and Teachers subclasses for registration, role identification, and detail lookup. Data is persistently stored in school_data.json.

Backend & OOP: Python (abc, json, pathlib)

App Wrapper: Streamlit
Frontend UI: HTML5, Tailwind CSS, JavaScript (ES6+), Lucide Icons

🚀 Getting Started

Clone the repository:

git clone https://github.com/arifansari001/EduCore-SMS.git
cd EduCore-SMS


Run as a standalone web app: Open index.html in your browser (or use VS Code Live Server).

Run with Streamlit:

pip install streamlit
streamlit run app.py


Built with ❤️ to showcase Python OOP, JSON data modeling, and modern UI engineering.
