import heapq


def brute_force(bookings):
    most = 0
    for check_in, _ in bookings:
        staying = sum(start <= check_in < end for start, end in bookings)
        most = max(most, staying)
    return most


def rooms_needed(bookings):
    checkouts = []
    for check_in, check_out in sorted(bookings):
        if checkouts and checkouts[0] <= check_in:
            heapq.heapreplace(checkouts, check_out)
        else:
            heapq.heappush(checkouts, check_out)
    return len(checkouts)


def top_k(scores, k):
    if k <= 0:
        return []
    heap = []
    for score in scores:
        if len(heap) < k:
            heapq.heappush(heap, score)
        elif score > heap[0]:
            heapq.heapreplace(heap, score)
    return sorted(heap, reverse=True)


def merge_feeds(feeds):
    heap = [(feed[0], which, 0) for which, feed in enumerate(feeds) if feed]
    heapq.heapify(heap)
    merged = []
    while heap:
        value, which, index = heapq.heappop(heap)
        merged.append(value)
        if index + 1 < len(feeds[which]):
            heapq.heappush(heap, (feeds[which][index + 1], which, index + 1))
    return merged
