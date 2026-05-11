import matplotlib.pyplot as plt
import numpy as np

def show_heatmap(U, slots=None, docks=None):
    U = np.array(U)

    plt.figure(figsize=(8, 5))
    plt.imshow(U, cmap="viridis", aspect="auto")

    # X-axis labels
    if slots is not None:
        labels = [t.strftime("%H:%M") for t in slots[:-1]]
        plt.xticks(range(len(labels)), labels=labels, rotation=45)
    else:
        plt.xticks(range(U.shape[1]))

    # Y-axis labels
    if docks is not None:
        plt.yticks(range(len(docks)), [f"Dock-{d}" for d in docks])
    else:
        plt.yticks(range(U.shape[0]))

    plt.xlabel("Time Slot")
    plt.ylabel("Dock")
    plt.title("Occupancy Matrix U")

    plt.colorbar(label="Occupied (1) / Empty (0)")

    plt.grid(color="white", linestyle="--", linewidth=0.3)
    plt.tight_layout()
    plt.show()

def show_row_totals(U, docks):
    totals = [sum(row) for row in U]

    plt.figure(figsize=(7, 4))
    plt.bar(range(len(docks)), totals, color="orange")

    plt.xticks(range(len(docks)), [f"Dock-{d}" for d in docks])
    plt.ylabel("Total Occupied Slots")
    plt.xlabel("Dock")
    plt.title("Row Utilization Totals")

    for i, v in enumerate(totals):
        plt.text(i, v + 0.1, str(v), ha="center")

    plt.tight_layout()
    plt.show()


