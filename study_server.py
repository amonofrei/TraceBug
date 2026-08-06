from dotenv import load_dotenv

# load the study-specific .env before importing the Flask application
load_dotenv()

from waitress import serve

from app import app


if __name__ == "__main__":
    app.config["DEBUG"] = False
    app.config["TESTING"] = False

    serve(
        app,
        host="127.0.0.1",
        port=5000,
        threads=4
    )