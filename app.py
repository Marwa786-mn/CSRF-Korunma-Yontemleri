
from flask import Flask, render_template_string, request
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)

# Deney ortamı için gizli anahtar
app.config["SECRET_KEY"] = "csrf-deney-anahtari"

# CSRF korumasını etkinleştir
csrf = CSRFProtect(app)

HTML = """
<!DOCTYPE html>
<head>
    <meta charset="UTF-8">
    <title>CSRF Güvenlik Deneyi</title>
</head>
<body>
    <h1>CSRF Koruma Testi</h1>

    <p>Bu uygulama CSRF Token korumasını
    göstermek için hazırlanmıştır.</p>

    <form method="POST">
    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
    
        <label>Test mesajı:</label>
        <input type="text" name="message" required>
        <button type="submit">Gönder</button>
    </form>

    <p>{{ result }}</p>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        result = "İstek başarıyla kabul edildi!"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)
