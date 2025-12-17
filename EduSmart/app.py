from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- ADMIN LOGIN ----------------
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # TEMP ADMIN CREDENTIALS
        if username == 'admin' and password == 'admin123':
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('admin_login.html', error="Invalid credentials")

    return render_template('admin_login.html')

# ---------------- ADMIN DASHBOARD ----------------
@app.route('/admin/dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html')

# ---------------- STUDENT MODULE ----------------
@app.route('/admin/students')
def admin_students():
    return render_template('admin_student.html')

@app.route('/admin/admission-form')
def admin_admission_form():
    return render_template('admin_admission_form.html')

@app.route('/admin/update-class')
def admin_update_class():
    return render_template('admin_update_class.html')

@app.route('/admin/view-student')
def admin_view_student():
    return render_template('admin_view_student.html')

@app.route('/admin/id-card')
def admin_id_card():
    return render_template('admin_id_card.html')

# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)
