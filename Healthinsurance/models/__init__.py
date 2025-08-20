from flask_sqlalchemy import SQLAlchemy
from Healthinsurance import db
# Optional: You can import all models here if you like
# from .SignUp import SignUp
# This makes models package-wide imports easier
from Healthinsurance.models.SignUp import SignUp

db = SQLAlchemy()

def db():
    return None