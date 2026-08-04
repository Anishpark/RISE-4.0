import numpy as np
import matplotlib.pyplot as plt

devices = np.arange(10,110,10)

latency_normal = []
latency_attack = []

packet_loss_normal = []
packet_loss_attack = []

for d in devices:

    normal_latency = 5 + d*0.02
    attack_latency = 5 + d*0.08

    normal_loss = d*0.005
    attack_loss = d*0.03

    latency_normal.append(normal_latency)
    latency_attack.append(attack_latency)

    packet_loss_normal.append(normal_loss)
    packet_loss_attack.append(attack_loss)

plt.figure()
plt.plot(devices, latency_normal, marker='o', label="Normal Network")
plt.plot(devices, latency_attack, marker='o', label="Under Attack")
plt.title("Latency Comparison")
plt.xlabel("Number of Devices")
plt.ylabel("Latency (ms)")
plt.legend()
plt.show()

plt.figure()
plt.plot(devices, packet_loss_normal, marker='o', label="Normal Network")
plt.plot(devices, packet_loss_attack, marker='o', label="Under Attack")
plt.title("Packet Loss Comparison")
plt.xlabel("Number of Devices")
plt.ylabel("Packet Loss (%)")
plt.legend()
plt.show()