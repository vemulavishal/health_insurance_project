from email.policy import default
from enum import unique
import random

from Healthinsurance import db
from Healthinsurance import Config
from sqlalchemy import DateTime
from sqlalchemy.testing import db
from sqlalchemy.testing.suite import DateTime
from Healthinsurance.extention import db
from sqlalchemy import create_engine
engine= create_engine('mysql+pymysql://root:root@localhost/healthinsurance?charset=utf8')
def generate_4digit_id():
    from Healthinsurance.models.SignUp import SignUp
    while True:
        new_id = f"{random.randint(1000, 9999):04d}"
        if not SignUp.query.filter_by(id=new_id).first():
            return new_id
class SignUp(db.Model):

    __tablename__ = 'usersignup'
    id = db.Column(db.Integer,primary_key= True,unique=True, default=generate_4digit_id)
    fullname = db.Column(db.String(200),nullable=False)
    emailid = db.Column(db.String(200),unique=True,nullable=False)
    password = db.Column(db.String(10),nullable = True)
    register_date = db.Column(db.DateTime,nullable= True)
    status = db.Column(db.String(10),default="Active")


    def __init__(self,fullname, status,emailid,password,register_date):
        self.id = generate_4digit_id()
        self.fullname = fullname
        self.emailid = emailid
        self.password = password
        self.register_date=register_date
        self.status=status
    def __repr__(self):
        return f"<User{self.fullname}>"
