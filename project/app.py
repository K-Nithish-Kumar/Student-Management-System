from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy student data
students = {
"second": [
{"name": "Aru", "roll": "201", "dept": "CSE"},
{"name": "Pri", "roll": "202", "dept": "IT"},
],
"third": [
{"name": "Kar", "roll": "301", "dept": "CSE"},
{"name": "Me", "roll": "302", "dept": "EEE"},
],
"fourth": [
{"name": "Div", "roll": "401", "dept": "CSE"},
{"name": "Sure", "roll": "402", "dept": "IT"},
]
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/students/<year>')
def show_students(year):
    year_map = {"second": "Second Year", "third": "Third Year", "fourth": "Fourth Year"}
    return render_template("students.html",
    year=year_map.get(year, "Unknown"),
    year_key=year,
    student_list=students.get(year, []))

# Add new student
@app.route('/add/<year>', methods=['POST'])
def add_student(year):
    name = request.form['name']
    roll = request.form['roll']
    dept = request.form['dept']
    students[year].append({"name": name, "roll": roll, "dept": dept})
    return redirect(url_for('show_students', year=year))

# Delete student by roll number (from form)
@app.route('/delete/<year>', methods=['POST'])
def delete_student(year):
    roll = request.form['roll']
    students[year] = [s for s in students[year] if s['roll'] != roll]
    return redirect(url_for('show_students', year=year))

if __name__ == "__main__":
    app.run(debug=True)