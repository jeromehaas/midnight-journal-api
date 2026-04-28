# IMPORTS
import os
import hmac
from functools import wraps
from flask import request, jsonify

# FUNCTION: REQUIRE BEARER TOKEN
def require_auth_token(fn):

    # FUNCTION WRAPPER
    @wraps(fn)
    def wrapper(*args, **kwargs):

        # GET MASTER SECRET TOKEN
        master_secret_token = os.getenv("APP_MASTER_SECRET_KEY")

        # CHECK FOR MASTER SECRET TOKEN
        if not master_secret_token:
            return jsonify({
                "error": "master secret token is not available"
            }), 500

        secret_token = request.headers.get("Authorization", "")

        # CHECK FOR SECRET TOKEN
        if not secret_token.startswith("Bearer "):
            return jsonify({
                "error": "Missing or invalid Authorization header"
            }), 401

        # GET RECEIVED TOKEN
        received_token = secret_token.removeprefix("Bearer ").strip()

        # CHECK RECEIVED TOKEN
        if not hmac.compare_digest(received_token, master_secret_token):
            return jsonify({
                "error": "Invalid token"
            }), 401

        # RETURN
        return fn(*args, **kwargs)

    # RETURN
    return wrapper
