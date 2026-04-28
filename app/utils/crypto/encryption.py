# IMPORTS
import os
from cryptography.fernet import Fernet, InvalidToken

# FUNCTION: GET FERNET
def get_fernet():

    # GET KEY
    key = os.getenv("APP_ENCRYPTION_KEY")

    # CHECK KEY
    if not key:
        raise RuntimeError("APP_ENCRYPTION_KEY is not configured.")

    # STRIP KEY
    key = key.strip()

    # ENCODE KEY
    encoded_key = key.encode("utf-8")

    # RETURN
    return Fernet(encoded_key)


# FUNCTION: ENCRYPT VALUE
def encrypt_value(value):

    # CHECK VALUE
    if value is None:
        value = ""

    # GET FERNET
    fernet = get_fernet()

    # ENCODE VALUE
    encoded_value = value.encode("utf-8")

    # GET ENCRYPTED VALUE
    encrypted_value = fernet.encrypt(encoded_value)

    # DECODE VALUE
    decoded_value = encrypted_value.decode("utf-8")

    # RETURN
    return decoded_value


# FUNCTION: DECRYPT VALUE
def decrypt_value(value):

    # CHECK VALUE
    if value is None:
        return ""

    # GET FERNET
    fernet = get_fernet()

    # TRY-CATCH BLOCK
    try:

        # ENCODE VALUE
        encoded_value = value.encode("utf-8")

        # GET DECRYPTED VALUE
        decrypted_value = fernet.decrypt(encoded_value)

        # DECODE VALUE
        decoded_value = decrypted_value.decode("utf-8")

        # RETURN
        return decoded_value

    # HANDLE ERRORS
    except InvalidToken:
        return "[Unable to decrypt]"