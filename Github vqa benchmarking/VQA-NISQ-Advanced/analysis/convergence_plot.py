
import matplotlib.pyplot as plt

def plot_convergence(values):
    plt.figure()
    plt.plot(values)
    plt.xlabel("Iteration")
    plt.ylabel("Energy")
    plt.title("VQE Convergence")
    plt.show()
