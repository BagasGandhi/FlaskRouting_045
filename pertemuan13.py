from flask import Flask, request, render_template_string

app = Flask(__name__)

# Halaman login langsung dibuat dengan Flask, tanpa file .html terpisah
login_form = """
<!DOCTYPE html>
<html>
<head>
    <title>Login Form</title>
    <!-- Contoh penggunaan static file (CSS) -->
    <link rel="stylesheet" type="text/css" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h2>Form Login</h2>
    <form method="POST">
        <label>Username:</label><br>
        <input type="text" name="username"><br><br>
        <label>Password:</label><br>
        <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Ambil data dari form
        username = request.form["username"]
        password = request.form["password"]

        # Cek login sederhana
        if username == "Bagas" and password == "123":
            return f"<h3>Selamat datang, {username}!</h3>"
        else:
            return "<h3>Login gagal, coba lagi!</h3>" + login_form
    return render_template_string(login_form)


if __name__ == "__main__":
    app.run(debug=True)
