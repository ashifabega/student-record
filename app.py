from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

FILE_NAME = "students.json"

# Load data from file
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as f:
        students = json.load(f)
else:
    students = {}

# Save data to file
def save_data():
    with open(FILE_NAME, "w") as f:
        json.dump(students, f, indent=4)

# Home page: show all students
@app.route('/')
def index():
    return render_template("index.html", students=students)

# Add student
@app.route('/add', methods=['POST'])
def add_student():
    roll = request.form['roll']
    name = request.form['name']
    marks = request.form['marks']
    students[roll] = {"name": name, "marks": marks}
    save_data()
    return redirect(url_for('index'))

# Delete student
@app.route('/delete/<roll>')
def delete_student(roll):
    if roll in students:
        del students[roll]
        save_data()
    return redirect(url_for('index'))

# Update student
@app.route('/update/<roll>', methods=['GET', 'POST'])
def update_student(roll):
    if request.method == 'POST':
        name = request.form['name']
        marks = request.form['marks']
        students[roll] = {"name": name, "marks": marks}
        save_data()
        return redirect(url_for('index'))
    return render_template("update.html", roll=roll, student=students[roll])

if __name__ == "__main__":
    app.run(debug=True)
