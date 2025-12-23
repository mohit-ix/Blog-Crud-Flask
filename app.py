from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from src.routes.error_handler import error_bp

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app():
  app = Flask(__name__)
  app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./testdb.db'
  app.config['JWT_SECRET_KEY'] = "averysecretkey"

  db.init_app(app)
  migrate.init_app(app, db)
  jwt.init_app(app)

  from src.routes.user import user_bp
  from src.routes.blog import blog_bp
  app.register_blueprint(user_bp)
  app.register_blueprint(blog_bp)
  app.register_blueprint(error_bp)
  
  return app

app = create_app()
app.debug = True
with app.app_context():
    db.create_all()

if __name__ == "__main__":
  app.run(debug=True)