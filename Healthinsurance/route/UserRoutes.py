from functools import wraps
from flask import request, abort, Response, redirect, app, json
import jwt
from flask import Blueprint, request, jsonify
from passlib.hash import sha256_crypt
import datetime

from pika.amqp_object import Method
from twisted.python.reflect import fullFuncName

from Healthinsurance.models.SignUp import SignUp
from Healthinsurance.extention import db
user_bp = Blueprint("user_bp", __name__)
def authorize(f):
    @wraps(f)
    def decorated_function(*args,**kwargs):
        if 'Session-Key' not in request.headers:
            abort(401)
        user = None
        token = request.headers['Session-Key'].replace('"', '')
        try:
            user = jwt.decode(token, "Test", leeway=30, algorithms=['HS256'])
        except Exception as e:
            print(str(e))
            abort(401)
        return f(user, *args, **kwargs)

    return decorated_function
@user_bp.route('/api/users/signup', methods=['POST'])
def user_signup():
    if request.method == 'POST':
        if request.is_json:
            data = request.get_json()
            # Check if user already exists
            existing_user = SignUp.query.filter_by(emailid=data['emailid']).first()
            if existing_user:
                return {"message": "User already exists", "type": "failure"}, 409

            # Hash the password
            hashed_password = sha256_crypt.encrypt(data['password'])

            # Parse registered date if provided, else use now
            try:
                registered_date = datetime.datetime.strptime(data.get('registereddate', ''), "%Y-%m-%dT%H:%M:%S")
            except Exception:
                registered_date = datetime.datetime.utcnow()

            # Create new user
            new_user = SignUp(
                # id = data['id'],
                fullname = data['fullname'],
                emailid= data['emailid'],
                password=hashed_password,
                register_date=datetime.datetime.utcnow(),
                status = 'new'
            )
            # print('new_user'.data)
            db.session.add(new_user)
            db.session.commit()
            # print(db)
            return {"message": f"User {new_user.fullname} registered successfully", "type": "success"}, 201
        else:
            return {"message": "Request payload is not in JSON format", "type": "failure"}, 400
    else:
        return {"message": "Method Not Allowed", "type": "failure"}, 405
@user_bp.route('/api/users/list_all/<id>', methods=['GET'])
@authorize
def user_login_list(*args,id):
    users = SignUp.query.filter(SignUp.id==id).all()
    results=[{
                "id":user.id,
                "fullname":user.fullname,
                "emailid":user.emailid,
                "password":user.password,
                "register_date":user.register_date,
                "status":user.status
            }for user in users]
    db.session.add_all(users)
    db.session.commit()
    return {"type": "success", "count": len(results), "message": results}
@user_bp.route('/api/users/login', methods=['POST'])
def user_login():
    if request.is_json:
        data = request.get_json()
        User = SignUp.query.filter_by(emailid=data['emailid']).first()
        if User is None:
            return{"type": "failure", "message": "User Not Found or Disabled, Kindly Register first"}
        # login_status = sha256_crypt.verify(data['password'], User.password)
        hashed_password = sha256_crypt.hash(data['password'])
        if hashed_password:
            jwt_payload =jwt.encode({"emailid":User.emailid,"id":User.id,"exp":datetime.datetime.now(tz=datetime.timezone.utc)+datetime.timedelta(minutes=1200)}, "Test",algorithm="HS256")
            user_details={'emailid':User.emailid,'id':User.id,'fullname':User.fullname,}
            resp = Response(json.dumps(
                {'type': 'success', 'message': 'Logged in Successfully', "session_key": jwt_payload,
                 'data': user_details}))
            resp.headers['Session-Key'] = jwt_payload
            return resp
        else:
            return {"type": "failure", "message": "Unknown User or bad password, Please retry"}
    else:
        return {"type": "failure", "message": "Data is not in Json format"}


if __name__ == "__main__":
    app.run(debug=True)