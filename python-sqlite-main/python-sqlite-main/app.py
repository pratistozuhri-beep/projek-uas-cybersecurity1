from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
import sqlite3

# ================soal.B,1.c ==================
# ========== PENAMBAHAN CODE DI PERKUAT ==========
from flask import session, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get('APP_SECRET_KEY', 'ganti_dgn_rahasia_yang_kuat') 
# ========== PENAMBAHAN CODE DI PERKUAT ==========
# ================soal.B,1.c ==================


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# app.py baris ±10 (DITAMBAHKAN)
from flask_wtf import CSRFProtect
csrf = CSRFProtect(app)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    grade = db.Column(db.String(10), nullable=False)

    def __repr__(self):
        return f'<Student {self.name}>'
    
# ================soal.B,1.c ==================
# ========== PENAMBAHAN CODE DI PERKUAT ==========
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username','')
        password = request.form.get('password','')
        # Simple demo credential (ganti dengan DB lookup + hashed pwd di implementasi nyata)
        if username == 'admin' and password == 'admin123':
            session['user'] = username
            flash('Login sukses', 'success')
            return redirect(url_for('index'))
        else:
            flash('Login gagal', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('Logged out', 'info')
    return redirect(url_for('login'))
# ========== PENAMBAHAN CODE DI PERKUAT ==========
# ================soal.B,1.c ==================

# ================soal.B,1.c ==================
# ========== PENAMBAHAN CODE DI PERKUAT ==========
@app.before_request
def require_login():
    public_endpoints = ['login', 'static']
    if request.endpoint and request.endpoint not in public_endpoints:
        if 'user' not in session:
            if request.method == 'POST':
                return "Unauthorized", 401
            return redirect(url_for('login'))
# ========== PENAMBAHAN CODE DI PERKUAT ==========
# ================soal.B,1.c ==================


# ================soal.B,2.a rentan==================
@app.route('/')
def index():
    # RAW Query
    students = db.session.execute(text('SELECT * FROM student')).fetchall()
    return render_template('index.html', students=students)
# ================soal.B,2.a rentan==================


# ================soal.B,1.a rentan==================
# ================soal.B,4.a rentan==================
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']
    age = request.form['age']
    grade = request.form['grade']
# ================soal.B,4.a rentan==================

    connection = sqlite3.connect('instance/students.db')
    cursor = connection.cursor()

    # RAW Query
    # db.session.execute(
    #     text("INSERT INTO student (name, age, grade) VALUES (:name, :age, :grade)"),
    #     {'name': name, 'age': age, 'grade': grade}
    # )
    # db.session.commit()

# ================soal.B,3.a rentan==================
    # query = f"INSERT INTO student (name, age, grade) VALUES ('{name}', {age}, '{grade}')"
    # cursor.execute(query) 
# ================soal.B,3.a rentan==================

# ================soal.B,3.c ==================
# ========== PENAMBAHAN CODE DI PERKUAT ==========
    cursor.execute(
    "INSERT INTO student (name, age, grade) VALUES (?, ?, ?)",
    (name, age, grade)
    )
# ========== PENAMBAHAN CODE DI PERKUAT ========== 
# ================soal.B,3.c ==================


    connection.commit()
    connection.close()
    return redirect(url_for('index'))

# ================ soal.B,4.a  rentan==================
# @app.route('/delete/<string:id>') 
# def delete_student(id):
#     # RAW Query
#     db.session.execute(text(f"DELETE FROM student WHERE id={id}"))
#     db.session.commit()
#     return redirect(url_for('index'))
# ================soal.B,1.a dan soal.B,4.a  rentan==================


# ================soal.B,4.c penambahan method post ==================
# ========== PENAMBAHAN CODE DI PERKUAT ==========
@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    # ================soal.B,3.a rentan==================
    db.session.execute(text("DELETE FROM student WHERE id=:id"), {"id": id})
    # ================soal.B,3.a rentan==================
    db.session.commit()
    return redirect(url_for('index'))
# ========== PENAMBAHAN CODE DI PERKUAT ==========
# ================soal.B,4.c penambahan method post ==================




@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        grade = request.form['grade']
        
        # RAW Query
        # ================soal.B,3.a rentan==================
        db.session.execute(text(f"UPDATE student SET name='{name}', age={age}, grade='{grade}' WHERE id={id}"))
        # ================soal.B,3.a rentan==================

        db.session.commit()
        return redirect(url_for('index'))
    else:
        # RAW Query
        student = db.session.execute(text(f"SELECT * FROM student WHERE id={id}")).fetchone()
        return render_template('edit.html', student=student)

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)

