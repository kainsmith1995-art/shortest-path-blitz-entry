import glob
import heapq
import os


def solve(inp):
    it = iter(map(int, inp.split()))
    n = next(it)
    m = next(it)
    q = next(it)
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        graph[u].append((next(it), next(it)))

    queries = []
    by_source = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        queries.append((s, t))
        by_source.setdefault(s, set()).add(t)

    answers = {}
    for source, targets in by_source.items():
        pending = targets - {source}
        if not pending:
            for target in targets:
                answers[(source, target)] = 0
            continue
        distances = [1 << 200] * n
        distances[source] = 0
        heap = [(0, source)]
        while heap and pending:
            distance, node = heapq.heappop(heap)
            if distance != distances[node]:
                continue
            if node in pending:
                answers[(source, node)] = distance
                pending.remove(node)
                if not pending:
                    break
            for neighbor, weight in graph[node]:
                candidate = distance + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    heapq.heappush(heap, (candidate, neighbor))
        for target in pending:
            answers[(source, target)] = -1
        for target in targets:
            if target == source:
                answers[(source, target)] = 0

    return "\n".join(str(answers[(s, t)]) for s, t in queries)


def main():
    inputs = glob.glob("/input/*.in")
    if not inputs:
        return
    with open(inputs[0], "rb") as stream:
        result = solve(stream.read())
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + os.path.basename(inputs[0])[:-3] + ".out", "w") as stream:
        stream.write(result)
        stream.write("\n")


if __name__ == "__main__":
    main()
