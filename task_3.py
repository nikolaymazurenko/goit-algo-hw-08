import heapq


def min_cost_to_connect_cables(cables):
    if any(c < 0 for c in cables):
        raise ValueError("Довжини кабелів не можуть бути від'ємними")
    if not cables:
        return 0
    if len(cables) == 1:
        return 0

    heap = cables[:]
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        heapq.heappush(heap, cost)

    return total_cost


def parse_cables(args):
    if not args:
        return [[4, 3, 2, 6], [8, 4, 6, 12], [1, 2, 3, 4, 5]]
    return [[int(x) for x in args]]


if __name__ == "__main__":
    import sys

    datasets = parse_cables(sys.argv[1:])
    for i, cables in enumerate(datasets):
        if i > 0:
            print()
        print(f"Кабелі: {cables}")
        print(f"Мінімальні витрати на з'єднання: {min_cost_to_connect_cables(cables)}")
