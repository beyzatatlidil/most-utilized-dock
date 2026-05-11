def count_rows_dc(U):
    R = len(U)
    T = len(U[0])

    if T == 1:
        return [U[i][0] for i in range(R)]

    mid = T // 2
    left = [row[:mid] for row in U]
    right = [row[mid:] for row in U]

    left_counts = count_rows_dc(left)
    right_counts = count_rows_dc(right)

    return [left_counts[i] + right_counts[i] for i in range(R)]

def best_row_dc(counts, start_idx=0):
    n = len(counts)

    if n == 1:
        return start_idx, counts[0]

    mid = n // 2
    left_row, left_val = best_row_dc(counts[:mid], start_idx)
    right_row, right_val = best_row_dc(counts[mid:], start_idx+mid)

    if left_val > right_val:
        return left_row, left_val
    elif right_val > left_val:
        return right_row, right_val
    else:
        return (left_row, left_val) if left_row < right_row else (right_row, right_val)

def most_used_dc(U):
    counts = count_rows_dc(U)
    return best_row_dc(counts)
