from src.data_prep import build_matrix
from src.sequential import most_used_sequential
from src.dac import most_used_dc
from src.plots_basic import show_heatmap, show_row_totals
import time

def main():
    csv_path = "data/events_example.csv"
    U, docks, slots = build_matrix(csv_path)

    R = len(U)
    T = len(U[0])
    total_ones = sum(sum(row) for row in U)

    print("Dock IDs:", docks)
    print("R:", R)
    print("T:", T)
    print("Total ones:", total_ones)

    # Sequential
    s_row, s_cnt = most_used_sequential(U)
    print("\nSequential:")
    print("  Best row:", s_row)
    print("  Dock ID:", docks[s_row])
    print("  Count:", s_cnt)

    # Sequential timing
    t0 = time.time()
    for _ in range(20):
        most_used_sequential(U)
    t1 = time.time()
    print("Sequential avg time:", (t1 - t0) / 20)

    # Divide & Conquer
    d_row, d_cnt = most_used_dc(U)
    print("\nDivide & Conquer:")
    print("  Best row:", d_row)
    print("  Dock ID:", docks[d_row])
    print("  Count:", d_cnt)

    # D&C timing
    t0 = time.time()
    for _ in range(20):
        most_used_dc(U)
    t1 = time.time()
    print("Divide & Conquer avg time:", (t1 - t0) / 20)

    # Plots
    show_heatmap(U, slots=slots, docks=docks)
    show_row_totals(U, docks)

if __name__ == "__main__":
    main()
