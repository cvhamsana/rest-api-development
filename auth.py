from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token


auth_bp = Blueprint(
    "auth",
    __name__
)


USERNAME = "admin"
PASSWORD = "admin123"



@auth_bp.route(
    "/login",
    methods=["POST"]
)
def login():

    data = request.get_json()


    if not data:

        return jsonify({
            "error":"JSON data required"
        }),400



    username = data.get("username")

    password = data.get("password")



    if username == USERNAME and password == PASSWORD:


        token = create_access_token(
            identity=username
        )


        return jsonify({

            "message":"Login Successful",

            "access_token":token

        }),200



    return jsonify({

        "error":"Invalid Username or Password"

    }),401