def eavesdrop(data):
    print("[EAVESDROPPER] Intercepted Data:", data)

def dos_attack(network):
    print("[ATTACK] DoS attack launched!")
    network.latency += 50
    network.packet_loss += 0.3

def unauthorized_access(username, password):
    fake_db = {"admin": "1234"}
    if fake_db.get(username) == password:
        return True
    return False