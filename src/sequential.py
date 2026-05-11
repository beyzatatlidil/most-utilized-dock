def most_used_sequential(U):
    best_row = 0
    best_count = -1

    for i in range(len(U)):
        count = sum(U[i])
        if count > best_count:
            best_count = count
            best_row = i

    return best_row, best_count
