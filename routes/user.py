from flask import Blueprint
from controllers.user import signup, login

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
auth_bp.route("/signup", methods=["POST"])(signup)
auth_bp.route("/login", methods=["POST"])(login)