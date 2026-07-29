from flask import Flask, render_template
from flask_jwt_extended import JWTManager
from flasgger import Swagger

from config import Config
from models import db
from routes import register_routes
from auth import auth_bp


app = Flask(__name__)

# Configuration
app.config.from_object(Config)


# Swagger
Swagger(app)


# JWT
jwt = JWTManager(app)


# Database
db.init_app(app)


# Create Tables
with app.app_context():
    db.create_all()


# API Routes
register_routes(app)


# Authentication Routes
app.register_blueprint(auth_bp)


# Web Login Page
@app.route("/web")
def web_login():
    return render_template("login.html")


# Dashboard Page
@app.route("/dashboard")
def dashboard():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)