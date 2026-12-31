
def window_sums(trips, k):
    """Tính tổng các khung k giờ bằng cửa sổ trượt."""
    n = len(trips)

    if not isinstance(k, int) or k < 1 or k > n:
        return []

    results = []
    total = 0

    # Tính tổng khung đầu tiên
    for i in range(k):
        total += trips[i]

    results.append(total)

    # Trượt cửa sổ sang phải
    for i in range(k, n):
        total += trips[i]
        total -= trips[i - k]
        results.append(total)

    return results


def busiest(trips, k):
    """Tìm khung đông nhất, bằng nhau chọn khung sớm nhất."""
    sums = window_sums(trips, k)

    if not sums:
        return None

    best_start = 0
    best_total = sums[0]

    for i in range(1, len(sums)):
        if sums[i] > best_total:
            best_total = sums[i]
            best_start = i

    return best_start, best_total


def quietest(trips, k):
    """Tìm khung vắng nhất, bằng nhau chọn khung sớm nhất."""
    sums = window_sums(trips, k)

    if not sums:
        return None

    best_start = 0
    best_total = sums[0]

    for i in range(1, len(sums)):
        if sums[i] < best_total:
            best_total = sums[i]
            best_start = i

    return best_start, best_total


def moving_average(trips, k):
    """Tính trung bình trượt, làm tròn 1 chữ số thập phân."""
    sums = window_sums(trips, k)

    if not sums:
        return []

    averages = []

    for total in sums:
        averages.append(round(total / k, 1))

    return averages
