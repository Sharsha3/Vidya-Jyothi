from flask import Flask, render_template, request, redirect, flash
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "vidyajyothi_secret_2025"


client = MongoClient("mongodb://localhost:27017/")
db = client["school"]
collection = db["attendance"]



@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about_page():
    return render_template("about.html")


@app.route("/academics")
def academics_page():
    return render_template("academics.html")


@app.route("/students")
def students_page():
    return render_template("students.html")


@app.route("/contact")
def contact_page():
    return render_template("contact.html")





@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        student = {
            "student_id": request.form["student_id"].strip(),
            "name":       request.form["name"].strip(),
            "class":      request.form["class"].strip(),
            "date":       request.form["date"],
            "status":     request.form["status"]
        }
        collection.insert_one(student)
        flash(f"Attendance recorded successfully for {student['name']}!", "success")
        return redirect("/list")
    return render_template("index.html")


# Attendance List
@app.route("/list")
def list_students():
    students = list(collection.find().sort("date", -1))
    return render_template("list.html", students=students)


# Edit Attendance
@app.route("/edit/<id>", methods=["GET", "POST"])
def edit(id):
    student = collection.find_one({"_id": ObjectId(id)})
    if not student:
        flash("Record not found.", "error")
        return redirect("/list")
    if request.method == "POST":
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "student_id": request.form["student_id"].strip(),
                "name":       request.form["name"].strip(),
                "class":      request.form["class"].strip(),
                "date":       request.form["date"],
                "status":     request.form["status"]
            }}
        )
        flash(f"Record for {request.form['name']} updated successfully!", "success")
        return redirect("/list")
    return render_template("edit.html", student=student)


# Delete Attendance
@app.route("/delete/<id>")
def delete(id):
    record = collection.find_one({"_id": ObjectId(id)})
    if record:
        collection.delete_one({"_id": ObjectId(id)})
        flash(f"Attendance record for {record['name']} deleted.", "success")
    return redirect("/list")


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)