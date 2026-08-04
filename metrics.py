import matplotlib.pyplot as plt

def plot_results(latencies, losses):
    plt.figure(figsize=(10,5))

    plt.subplot(1,2,1)
    plt.plot(latencies, marker='o')
    plt.title("Latency Over Time")

    plt.subplot(1,2,2)
    plt.plot(losses, marker='x', color='red')
    plt.title("Packet Loss Over Time")

    plt.show()