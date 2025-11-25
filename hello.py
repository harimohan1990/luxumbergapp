from flask import Flask
from models.user import db
from routes.user  import auth_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mydb.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(auth_bp, url_prefix="/auth")

@app.route("/")
def home():
    return "Running!"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   #
    app.run(debug=True)
