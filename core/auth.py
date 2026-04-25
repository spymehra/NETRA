tokens = {"admin": "netra123"}

def authenticate(token):
    return token in tokens.values()