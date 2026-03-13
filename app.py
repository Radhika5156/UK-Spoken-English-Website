from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

FILE = "users.csv"

# Create CSV if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["name","email","phone","course","password"])
    df.to_csv(FILE,index=False)


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        course = request.form.get("course")
        password = request.form.get("password")

        df = pd.read_csv(FILE)

        new_user = {
            "name": name,
            "email": email,
            "phone": phone,
            "course": course,
            "password": password
        }

        df = pd.concat([df, pd.DataFrame([new_user])], ignore_index=True)
        df.to_csv(FILE, index=False)

        return redirect("/login")

    return render_template("signup.html")


@app.route("/login", methods=["GET","POST"])
def login():

    error = ""

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"].strip()

        df = pd.read_csv(FILE)

        user = df[(df["email"] == email) & (df["password"] == password)]

        if len(user) > 0:

            name = user.iloc[0]["name"]

            return f"""
            <h2 style='text-align:center;margin-top:60px;'>
            Welcome {name} 🎉
            </h2>

            <p style='text-align:center;font-size:18px;'>
            You are now part of the U.K. Institute family.
            <br><br>
            Where Fluency Meets Personality
            </p>
            """

        else:
            error = "Invalid Email or Password"

    return render_template("login.html", error=error)


# ADMIN PANEL
@app.route("/admin")
def admin():

    df = pd.read_csv(FILE)

    students = df.to_dict(orient="records")

    return render_template("admin.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)