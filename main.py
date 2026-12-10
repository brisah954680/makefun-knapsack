# knap1-seg1-mango-ledger-481516
import sys
from bisect import bisect_right


def dense_capacity(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        cand = [-1] * w + list(map(v.__add__, dp[:cap + 1 - w]))
        dp = list(map(max, dp, cand))
    return dp[cap]


def dense_value(items, cap, total_value):
    inf = 10 ** 18
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        cand = [inf] * v + list(map(w.__add__, dp[:total_value + 1 - v]))
        dp = list(map(min, dp, cand))
    for val in range(total_value, -1, -1):
        if dp[val] <= cap:
            return val
    return 0


# knap1-seg2-velvet-compass-90210
def meet_in_middle(items, cap):
    mid = len(items) // 2
    left, right = items[:mid], items[mid:]

    def subsets(part):
        ws = [0]
        vs = [0]
        for w, v in part:
            ws += [x + w for x in ws]
            vs += [x + v for x in vs]
        return ws, vs

    rws, rvs = subsets(right)
    pw = []
    pv = []
    best = -1
    for w, v in sorted(zip(rws, rvs)):
        if w > cap:
            break
        if v > best:
            pw.append(w)
            pv.append(v)
            best = v
    lws, lvs = subsets(left)
    ans = 0
    for w, v in zip(lws, lvs):
        if w <= cap:
            total = v + pv[bisect_right(pw, cap - w) - 1]
            if total > ans:
                ans = total
    return ans


def sparse_frontier(items, cap):
    ws = [0]
    vs = [0]
    for w, v in items:
        k = bisect_right(ws, cap - w)
        size = len(ws)
        new_w = []
        new_v = []
        append_w = new_w.append
        append_v = new_v.append
        i = j = 0
        best = -1
        while i < size or j < k:
            if j >= k or (i < size and ws[i] < ws[j] + w):
                cw, cv = ws[i], vs[i]
                i += 1
            elif i >= size or ws[j] + w < ws[i]:
                cw, cv = ws[j] + w, vs[j] + v
                j += 1
            else:
                cw = ws[i]
                shifted = vs[j] + v
                cv = vs[i] if vs[i] >= shifted else shifted
                i += 1
                j += 1
            if cv > best:
                append_w(cw)
                append_v(cv)
                best = cv
        ws, vs = new_w, new_v
    return vs[-1]


# knap1-seg3-quiet-harbor-13579
def solve_one(items, cap):
    base = 0
    filtered = []
    total_w = 0
    total_v = 0
    for w, v in items:
        if v <= 0:
            continue
        if w == 0:
            base += v
        elif w <= cap:
            filtered.append((w, v))
            total_w += w
            total_v += v
    if not filtered or cap == 0:
        return base
    if total_w <= cap:
        return base + total_v
    n = len(filtered)
    dense_dim = cap if cap < total_v else total_v
    dense_cost = n * dense_dim
    if n <= 44 and (1 << ((n + 1) // 2)) * 6 < dense_cost:
        return base + meet_in_middle(filtered, cap)
    if dense_cost <= 30000000:
        if cap <= total_v:
            return base + dense_capacity(filtered, cap)
        return base + dense_value(filtered, cap, total_v)
    if n <= 44:
        return base + meet_in_middle(filtered, cap)
    filtered.sort()
    return base + sparse_frontier(filtered, cap)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        if pos + 1 >= len(data):
            break
        n, cap = data[pos], data[pos + 1]
        pos += 2
        items = []
        append = items.append
        for _ in range(n):
            if pos + 1 >= len(data):
                break
            append((data[pos], data[pos + 1]))
            pos += 2
        out.append(str(solve_one(items, cap)))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
