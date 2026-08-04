def encrypt(data):
    return ''.join(chr(ord(c)+2) for c in data)

def decrypt(data):
    return ''.join(chr(ord(c)-2) for c in data)

def authenticate(username, password):
    users = {"user1": "pass123"}
    return users.get(username) == password