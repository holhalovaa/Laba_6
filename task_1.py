from flask import Flask, render_template

app = Flask(__name__)

students = [
    {"id": 1, "name": "Иван Иванов", "age": 20, "grade": 4.5},
    {"id": 2, "name": "Мария Петрова", "age": 21, "grade": 4.8},
    {"id": 3, "name": "Алексей Сидоров", "age": 19, "grade": 4.2},
    {"id": 4, "name": "Елена Кузнецова", "age": 22, "grade": 5.0}
]

@app.route('/')
def index():
    return render_template('table.html', students=students)

if __name__ == '__main__':
    app.run(debug=True)