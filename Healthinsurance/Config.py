import os
from pathlib import Path
from Healthinsurance import app
basedir = Path(__file__).resolve().parent.parent

class Config():
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:root@localhost:3306/healthinsurance?charset=utf8"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
class DevelopmentConfig(Config):
    DEBUG = True