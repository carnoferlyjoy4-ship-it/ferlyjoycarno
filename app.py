from flask import Flask, jsonify, request, render_template_string, redirect, url_for

app = Flask(__name__)

# Sample student data
students = [
    {"id": 1, "name": "Juan", "grade": 85, "section": "Zechariah"},
    {"id": 2, "name": "Maria", "grade": 90, "section": "Zechariah"},
    {"id": 3, "name": "Pedro", "grade": 70, "section": "Zion"}
]

# -----------------------------
# HOME
# -----------------------------
@app.route('/')
def home():
    return """
    <h1>Student API System</h1>
    <ul>
        <li><a href='/students'>View Students</a></li>
        <li><a href='/add_student_form'>Add Student</a></li>
        <li>Check Grade: /student?grade=75</li>
    </ul>
    """

# -----------------------------
# PASS OR FAIL CHECK
# -----------------------------
@app.route('/student')
def check_grade():

    grade = int(request.args.get('grade', 0))
    remarks = "Pass" if grade >= 75 else "Fail"

    return jsonify({
        "name": "Juan",
        "grade": grade,
        "section": "Zechariah",
        "remarks": remarks
    })

# -----------------------------
# SHOW ALL STUDENTS
# -----------------------------
@app.route('/students')
def list_students():

    html = """
    <h2>Student List</h2>

    <ul>
    {% for s in students %}
        <li>
        ID: {{s.id}} - {{s.name}}
        (Grade: {{s.grade}}, Section: {{s.section}})
        <a href="/student/{{s.id}}">View</a>
        <a href="/edit_student/{{s.id}}">Edit</a>
        </li>
    {% endfor %}
    </ul>

    <br>
    <a href="/add_student_form">Add Student</a>
    """

    return render_template_string(html, students=students)

# -----------------------------
# SHOW ONE STUDENT
# -----------------------------
@app.route('/student/<int:id>')
def get_student(id):

    student = next((s for s in students if s["id"] == id), None)

    if not student:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student)

# -----------------------------
# ADD STUDENT FORM
# -----------------------------
@app.route('/add_student_form')
def add_student_form():

    html = """
    <h2>Add New Student</h2>

    <form action="/add_student" method="POST">

    Name:
    <input type="text" name="name" required><br><br>

    Grade:
    <input type="number" name="grade" required><br><br>

    Section:
    <input type="text" name="section" required><br><br>

    <input type="submit" value="Add Student">

    </form>

    <br>
    <a href="/students">Back</a>
    """

    return render_template_string(html)

# -----------------------------
# ADD STUDENT (POST)
# -----------------------------
@app.route('/add_student', methods=['POST'])
def add_student():

    name = request.form.get("name")
    grade = int(request.form.get("grade"))
    section = request.form.get("section")

    new_id = len(students) + 1

    new_student = {
        "id": new_id,
        "name": name,
        "grade": grade,
        "section": section
    }

    students.append(new_student)

    return jsonify({
        "message": "Student added successfully!",
        "student": new_student
    })

# -----------------------------
# EDIT STUDENT
# -----------------------------
@app.route('/edit_student/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    student = next((s for s in students if s["id"] == id), None)

    if not student:
        return "Student not found", 404

    if request.method == 'POST':

        student["name"] = request.form["name"]
        student["grade"] = int(request.form["grade"])
        student["section"] = request.form["section"]

        return redirect(url_for('list_students'))

    html = """
    <h2>Edit Student</h2>

    <form method="POST">

    Name:
    <input type="text" name="name" value="{{student.name}}"><br><br>

    Grade:
    <input type="number" name="grade" value="{{student.grade}}"><br><br>

    Section:
    <input type="text" name="section" value="{{student.section}}"><br><br>

    <button type="submit">Update</button>

    </form>

    <br>
    <a href="/students">Back to List</a>
    """

    return render_template_string(html, student=student)

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)
