
from flask import Flask
from api.products import bp as products_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(products_bp, url_prefix="/api")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
