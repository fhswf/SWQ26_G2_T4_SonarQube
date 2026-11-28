import os
from hashlib import pbkdf2_hmac

salt = os.urandom(16)
hash = pbkdf2_hmac('sha256', password, salt, 100000)
