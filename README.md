# 🎓 Student Management System

A Flask-based Student Management System that allows users to manage student records efficiently.

## 🚀 Features

- ➕ Add Student
- 📋 View Students
- ✏️ Update Student
- 🗑️ Delete Student
- 🗄️ SQLite Database
- 🐳 Docker Support
- ☁️ AWS EC2 Deployment

---

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Docker
- Git
- GitHub
- AWS EC2

---

## 📂 Project Structure

```
student_management/
│── app.py
│── Dockerfile
│── requirements.txt
│── .gitignore
│── static/
│── templates/
└── README.md
```

---

## ▶️ Run Locally

Clone the repository

```bash
git clone https://github.com/Pidugu-Abhishek/student_management.git
```

Go into the project

```bash
cd student_management
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

## 🐳 Docker

Build the Docker image

```bash
docker build -t student_management .
```

Run the container

```bash
docker run -p 5000:5000 student_management
```

---

## ☁️ AWS EC2 Deployment

This application was deployed on AWS EC2 using Docker.

Deployment Steps:

- Launch Ubuntu EC2 instance
- Install Docker
- Clone GitHub repository
- Build Docker image
- Run Docker container
- Open port 5000 in Security Group
- Access application using Public IP

---

## 📸 Screenshots

Add screenshots here:

- Home Page
- Add Student
- View Students
- AWS EC2
- Docker Container

---

## 📌 Future Improvements

- User Authentication
- Search Students
- Bootstrap UI
- Docker Compose
- Nginx
- GitHub Actions CI/CD

---

## 👨‍💻 Author

**Abhishek Pidugu**

GitHub:
https://github.com/Pidugu-Abhishek
