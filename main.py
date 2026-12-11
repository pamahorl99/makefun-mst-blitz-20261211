"""Minimum spanning tree weight, exact, for one graph per run.

Reads the only file in /input (<id>.in: "n m" then m lines "u v w",
0-based vertices, 0 <= w < 2**62) and writes the MST total weight, or
-1 when the graph is disconnected, to /output/<id>.out.

Method: Kruskal.  Every edge is packed into one integer
(w << 32) | (u << 16) | v -- vertices fit in 16 bits because
n <= 50,000 -- so sorting the packed list sorts by weight, and the
union-find scan unpacks endpoints with shifts.  The scan stops as
soon as n - 1 edges are taken, which skips most of the sorted list
on dense or low-weight graphs.

Parsing dominates at these sizes, so large inputs are parsed by the
json module's C scanner: the input format is fixed (decimal integers
separated by single spaces and newlines), so translating separators
to commas and wrapping in brackets yields a JSON array of the same
integers.  Small inputs use split/map instead, avoiding the json
import cost.  All arithmetic is exact Python integer arithmetic, so
weights near 2**62 and totals past 2**63 stay exact.
"""

from os import listdir

_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    # Header first: a graph with fewer than n - 1 edges cannot be
    # connected, and one vertex is trivially connected.
    head = data[:data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    if len(data) > 1000000:
        from json import loads
        nums = loads(b"[" + data.translate(_SEPARATORS).rstrip(b",") + b"]")
    else:
        nums = list(map(int, data.split()))

    it = iter(nums[2:])
    edges = [w << 32 | u << 16 | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        uv = e & 4294967295
        u = uv >> 16
        v = uv & 65535
        pu = parent[u]
        pv = parent[v]
        # Equal parents (including a loop, or a vertex whose parent
        # is the other endpoint) already share a component.
        if pu == pv:
            continue
        ru = pu
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = pv
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += e >> 32
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out, "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
