# IMPORTS
import os
import hmac
from flask import jsonify, Blueprint, request

# CREATE BLUEPRINT
authorizer_bp = Blueprint("authorizer", __name__)

# ROUTE: CHECK PASS PHRASE
@authorizer_bp.route('/authorizer', methods=['GET'])
def get_auth_key():


    # GET PASS PHRASE
    received_secret_key_token = request.headers.get('Authorization', '')

    # CHECK FOR MASTER SECRET TOKEN
    if not received_secret_key_token:
        return jsonify({
            "error": "secret key token is not available"
        }), 500

    # STRIP MASTER SECRET TOKEN
    received_secret_key_token = received_secret_key_token.removeprefix("Bearer").strip()
    print(received_secret_key_token)

    # GET EXPECTED SECRET KEY
    expected_secret_key_token = os.getenv("APP_SECRET_KEY")
    print(expected_secret_key_token)

    # CHECK SECRET KEY
    if not hmac.compare_digest(expected_secret_key_token, received_secret_key_token):
        return jsonify({
            "error": "Invalid token"
        }), 401

    # GET MASTER KEY TOKEN
    master_key_token = os.getenv("APP_MASTER_SECRET_KEY")

    # SEND RESPONSE
    return jsonify(
        {
            "masterSecretKey": master_key_token,
         }
    )