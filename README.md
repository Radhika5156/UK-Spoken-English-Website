# U.K. Institute of Spoken English & Personality Development Website

A web application developed using **Flask (Python)** for managing student registrations for a Spoken English institute.

The website allows students to register and login, while the admin can view all registered students through an admin dashboard.

---

## 🌐 Live Website

https://uk-spoken-english-website.onrender.com

---

## 🚀 Features

* Student Signup / Registration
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

![Home Page](screenshots/Home Page.png)

### Signup Page

![Signup Page](screenshots/Signup Page.png)

### 🔐 Login Page

![Login Page](screenshots/Login Page.png)

### 📝 Admission Page

![Admin Dashboard](screenshots/Admin Page.png)


### 📊 Student Data (Admin View)
![Admin](images/adminV.png)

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

## 👩‍💻 Author

**Radhika Vyas**

Student Project – Web Development using Flask

---

## 🔮 Future Improvements

* Admin login authentication
* Database integration (MySQL / MongoDB)
* Student course management system
* Email notification after registration
* Payment gateway integration

---

## ⚠ Disclaimer

This project was developed for **educational and demonstration purposes only**.
The institute name and content are used only to demonstrate the functionality of the web application and do not represent the official website of the institute.

---

## 📜 License

This project is created for educational purposes.
