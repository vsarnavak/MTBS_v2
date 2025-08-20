from flask import request, jsonify, make_response
from flask import current_app as app
from functools import wraps
import json
import jwt
# from models import User

def auth_fn(fn):
    @wraps(fn)
    def decorated(*args, **kwargs):
        try:
            token = request.headers.get('Authorization')
            print(token)
            if not token:
                print('yo')
                return jsonify({'msg' : 'token missing'}), 400
            obj = jwt.decode(token, 'onepiece', algorithms=['HS256'])
            return fn(*args, **kwargs)
        except Exception as e :
            print(e)
            return jsonify({'msg' : 'error'}), 400
    return decorated

