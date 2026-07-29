from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("index.html")

# ---------------- ABOUT ----------------

@app.route("/about")
def about():
    return render_template("about.html")

# ---------------- SERVICES ----------------

@app.route("/services")
def services():
    return render_template("services.html")

# ---------------- TRAINERS ----------------

@app.route("/trainers")
def trainers():
    return render_template("trainers.html")

# ---------------- BMI ----------------

@app.route("/bmi")
def bmi():
    return render_template("bmi.html")

# ---------------- MEMBERSHIP ----------------

@app.route("/membership")
def membership():
    return render_template("membership.html")

# ---------------- GALLERY ----------------

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

# ---------------- CONTACT ----------------

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        # (Optional) Contact form processing
        return redirect("/")

    return render_template("contact.html")

# ---------------- REGISTER ----------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        age = request.form["age"]
        gender = request.form["gender"]
        goal = request.form["goal"]
        plan = request.form["plan"]
        address = request.form["address"]
        joining_date = request.form["joining_date"]

        conn = sqlite3.connect("gym.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO members
        (name,email,phone,age,gender,goal,plan,address,joining_date)

        VALUES (?,?,?,?,?,?,?,?,?)

        """, (

            name,
            email,
            phone,
            age,
            gender,
            goal,
            plan,
            address,
            joining_date

        ))

        conn.commit()
        conn.close()

        return render_template("success.html")

    return render_template("register.html")

# ---------------- ADMIN ----------------

@app.route("/admin")
def admin():

    conn = sqlite3.connect("gym.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM members")

    members = cursor.fetchall()

    conn.close()

    return render_template("admin.html", members=members)

# ---------------- RUN ----------------

if __name__ == "__main__":
    app.run(debug=True)