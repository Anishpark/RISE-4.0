import time
import random
from config import BASE_LATENCY, BASE_PACKET_LOSS

class Network:
    def __init__(self):
        self.latency = BASE_LATENCY
        self.packet_loss = BASE_PACKET_LOSS

    def transmit(self, data):
        if random.random() < self.packet_loss:
            return None

        time.sleep(self.latency / 1000)
        return data