from flask import Flask, render_template

app = Flask(__name__)

# Ruta para landing page
@app.route("/")
def landing():
    return render_template("landing.html")

# Ruta para la app principal
@app.route("/app")
def main_app():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)