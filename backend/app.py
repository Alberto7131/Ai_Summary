from flask import Flask
from routes.review_routes import review_routes
from logger import get_logger

app = Flask(__name__)
logger = get_logger(__name__)

app.register_blueprint(review_routes, url_prefix="/api")

@app.errorhandler(ValueError)
def handle_value_error(e):
    logger.warning(str(e))
    return {"error": str(e)}, 400


@app.errorhandler(Exception)
def handle_error(e):
    logger.error(str(e))
    return {"error": str(e)}, 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
