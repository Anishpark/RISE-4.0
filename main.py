from network import Network
from attacks import eavesdrop, dos_attack, unauthorized_access
from security import encrypt, decrypt, authenticate
from metrics import plot_results
from config import NUM_PACKETS

network = Network()

latencies = []
losses = []

print("---- 5G Network Simulation Started ----")

# Authentication check
if not authenticate("user1", "pass123"):
    print("Access Denied")
    exit()

print("User Authenticated\n")

for i in range(NUM_PACKETS):
    data = f"Packet {i}"

    # Encrypt data
    encrypted_data = encrypt(data)

    # Simulate transmission
    result = network.transmit(encrypted_data)

    # Eavesdropping attack
    if i == 10:
        eavesdrop(encrypted_data)

    # DoS attack
    if i == 20:
        dos_attack(network)

    if result:
        decrypted = decrypt(result)
        print("Received:", decrypted)
    else:
        print("Packet Lost")

    latencies.append(network.latency)
    losses.append(network.packet_loss)

# Unauthorized access test
print("\nUnauthorized Access Attempt:",
      unauthorized_access("attacker", "hack"))

# Plot results
plot_results(latencies, losses)