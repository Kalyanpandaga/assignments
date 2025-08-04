from flask import Flask
from app.routes.url_routes import url_bp

app = Flask(__name__)
app.register_blueprint(url_bp)