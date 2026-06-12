from flask import Blueprint

health_bp = Blueprint("health", __name__)

@health_bp.route("/health", methods=["GET"])
def health():
    """
    basic route to allow docker to check the status of the server
    """
    return {
        'status': 'ok'
    }