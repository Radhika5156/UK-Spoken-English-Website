<img width="330" height="529" alt="image" src="https://github.com/user-attachments/assets/af3725e5-65bd-47b8-a033-505d084dd633" /># U.K. Institute of Spoken English & Personality Development Website

A web application developed using **Flask (Python)** for managing student registrations for a Spoken English institute.

The website allows students to register and login, while the admin can view all registered students through an admin dashboard.

---

## 🌐 Live Website

https://uk-spoken-english-website.onrender.com

---

## 🚀 Features

* Student Registration (Admission Form)
* Student Login System
* Admin Dashboard to view registered students
* Admission form for courses
* Responsive UI using Bootstrap
* Data stored using CSV file
* Deployed online using Render

---

## 🛠 Technologies Used

* Python
* Flask
* HTML
* CSS
* Bootstrap
* Pandas
* Gunicorn
* Render (Deployment)

---

## 📸 Website Screenshots

### 🏠 Home Page

![Home Page](screenshots/Home.png)

### Signup Page

![Signup Page](screenshots/Signup.png)

### 🔐 Login Page

![Login Page](screenshots/Login.png)

### 📝 Admission Page

![Admin Dashboard](screenshots/admission.png)


### 📊 Student Data (Admin View)

![Admin](screenshots/admin.png)

---

## 📂 Project Structure

```
UK-Spoken-English-Website
│
app.py
users.csv
requirements.txt
README.md
│
templates/
    home.html
    signup.html
    login.html
    admin.html
│
static/
    css/
    images/
│
screenshots/
    home.png
    signup.png
    login.png
    admin.png
    admission.png
```

---

## ⚙ Installation (Run Locally)

### 1 Clone the repository

```
git clone https://github.com/Radhika5156/UK-Spoken-English-Website.git
```

### 2 Go to the project folder

```
cd UK-Spoken-English-Website
```

### 3 Install dependencies

```
pip install -r requirements.txt
```

### 4 Run the application

```
python app.py
```

### 5 Open browser

```
http://127.0.0.1:5000
```

---

## 👨‍💻 Admin Panel

Admin can view registered students at:

```
/admin
```

Example:

```
http://127.0.0.1:5000/admin
```

---

## 👩‍💻 Developer

**Radhika Vyas**

Freelance Web Developer  
Developed for a local Spoken English Institute

---

## 🔮 Future Improvements

* Admin login authentication
* Database integration (MySQL / MongoDB)
* Student course management system
* Email notification after registration
* Payment gateway integration

---

## 📌 Project Note

This website was developed as a **real-world client project** for a Spoken English & Personality Development Institute.

The application is designed to handle student registrations, login functionality, and basic admin-level data management.

---

## 📜 License

This project is developed for client use.  
Code reuse or distribution should be done with permission.
