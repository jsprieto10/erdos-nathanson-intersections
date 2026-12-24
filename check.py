"""Finite consistency checks for PROOF.md. Run with python3 -I check.py."""


def common(a, m, n):
    return {x for x in a if m - x in a and n - x in a and 2 * x not in (m, n)}


def path_check(limit=10):
    pairs = hits = cuts = anchored = 0
    for mask in range(1 << limit):
        a = {i + 1 for i in range(limit) if mask & (1 << i)}
        by_sum = [[] for _ in range(2 * limit + 1)]
        for i in a:
            for j in a:
                if i < j:
                    by_sum[i + j].append((i, j))
        for n in range(2, 2 * limit + 1):
            for m in range(1, n):
                pairs += 1
                direct = common(a, m, n)
                graph = {}
                for i, j in by_sum[m] + by_sum[n]:
                    graph.setdefault(i, []).append(j)
                    graph.setdefault(j, []).append(i)
                paths, seen, loop_centers = [], set(), set()
                for x, neighbors in graph.items():
                    if x in seen or len(neighbors) != 1:
                        continue
                    path = [x]
                    while True:
                        cur = path[-1]
                        assert cur not in seen
                        seen.add(cur)
                        options = [y for y in graph[cur] if len(path) == 1 or y != path[-2]]
                        if not options:
                            break
                        assert len(options) == 1
                        path.append(options[0])
                    sums = [u + v for u, v in zip(path, path[1:])]
                    assert all(s != t for s, t in zip(sums, sums[1:]))
                    if n >= 2 * m:
                        assert len(path) <= 4
                        assert len(path) < 4 or sums[1] == m
                    ends = [y for y in (path[0], path[-1]) if 2 * y in (m, n)]
                    assert len(ends) <= 1
                    if ends:
                        loop_centers.add(ends[0])
                        anchored += 1
                        ordered = path if path[0] == ends[0] else path[::-1]
                        sign = 1 if 2 * ends[0] == m else -1
                        for i, y in enumerate(ordered):
                            offset = (i + 1) // 2 if i % 2 else -(i // 2)
                            assert y == ends[0] + sign * offset * (n - m)
                    if len(path) >= 3:
                        paths.append(path)
                assert seen == graph.keys()
                assert {x for path in paths for x in path[1:-1]} == direct
                triples = {(m - y, y, n - y) for y in a if m - y in a and n - y in a}
                assert {y for x, y, z in triples} == direct | loop_centers
                assert len(triples) == len(direct) + len(loop_centers)
                hits += len(direct) >= 4
                for t in range(1, len(direct) + 1):
                    left, centers = t, set()
                    for path in paths:
                        take = min(left, len(path) - 2)
                        segment = path[:take + 2]
                        centers.update(segment[1:-1])
                        left -= take
                        if not left:
                            break
                    assert len(centers) == t and centers <= direct
                    cuts += 1
    assert hits > 0 and anchored > 0
    print('Path check:', 1 << limit, 'sets;', pairs, 'pairs;', hits, 'hits >= 4;', cuts, 'cuts;',
          anchored, 'anchored components')


def patterns(total, minimum=(1, 0)):
    # Sort components. A path with an even number of edges may be reversed
    # to begin with m. For an odd number of edges retain both initial labels.
    if not total:
        yield ()
    for t_i in range(minimum[0], total + 1):
        for start in range(1 if t_i % 2 else 2):
            item = (t_i, start)
            if item >= minimum:
                for rest in patterns(total - t_i, item):
                    yield (item,) + rest


def rows_for(pattern):
    h = len(pattern)
    for i, (t_i, start) in enumerate(pattern):
        row = tuple(int(i == j) for j in range(h + 2))
        yield row
        for step in range(t_i + 1):
            label = (0,) * h + (1, (start + step) % 2)
            row = tuple(a - b for a, b in zip(label, row))
            yield row


def extend(basis, row):
    # Fraction-free elimination over Q. Rows enter in pivot order of discovery.
    for j, pivot in basis:
        if row[j]:
            row = tuple(pivot[j] * a - row[j] * b for a, b in zip(row, pivot))
    for j, value in enumerate(row):
        if value:
            return basis + ((j, row),)
    return basis


def loop_rank_check():
    # lo and hi are the numbers of centers certified starting at m/2 and n/2.
    # Scale all anchored rows by 2. Test all subsets for t=4,5, including h=0.
    cases = count = 0
    for t in (4, 5):
        for lo in range(t + 1):
            for hi in range(t - lo + 1):
                if lo + hi == 0:
                    continue
                for pattern in patterns(t - lo - hi):
                    count += 1
                    h = len(pattern)
                    rows = list(rows_for(pattern))
                    for label, length in enumerate((lo, hi)):
                        if not length:
                            continue
                        row = (0,) * h + (1, label)
                        rows.append(row)
                        for step in range(length):
                            target = (0,) * h + (2, 2 * ((1 + label + step) % 2))
                            row = tuple(a - b for a, b in zip(target, row))
                            rows.append(row)
                    v, s = len(rows), h + 2
                    assert v == t + 2 * h + int(lo > 0) + int(hi > 0)
                    cases += check_subsets(rows, t, s, strict_empty=True)
    print('Anchored rank check:', count, 'patterns;', cases, 'subsets')


def check_subsets(rows, t, s, strict_empty=False):
    v = len(rows)

    def visit(i, size, basis):
        if i == v:
            if size == v:
                assert len(basis) == s
            elif size or strict_empty:
                assert 3 * t * (s - len(basis)) < (t + 2) * (v - size)
            return 1
        return (visit(i + 1, size, basis)
                + visit(i + 1, size + 1, extend(basis, rows[i])))

    subsets = visit(0, 0, ())
    assert subsets == 1 << v
    return subsets


def rank_check():
    count = cases = 0
    for t in range(3, 7):
        near, far = [], []
        for pattern in patterns(t):
            h = len(pattern)
            if t == 3 and h != 3:
                continue
            count += 1
            s, v = h + 2, t + 2 * h
            rows = tuple(rows_for(pattern))
            assert len(rows) == len(set(rows)) == v
            assert (t + 2) * v - 3 * t * s == (t - 4) * (t - h) >= 0
            if (t + 2) * v == 3 * t * s:
                near.append(v)
                if all(k == 1 or (k == 2 and start == 1) for k, start in pattern):
                    far.append(v)

            cases += check_subsets(rows, t, s)
        expected = (6, 8) if t == 4 else (3 * t, 3 * t)
        assert (min(near), min(far)) == expected
    print('Rank check:', count, 'patterns up to reversal/permutation;', cases, 'subsets')


def witness(vertices, m, n):
    a = set(vertices)
    assert len(a) == len(vertices) and min(a) >= 1
    assert len(common(a, m, n)) >= 4
    return sum(1 << (x - 1) for x in a)


def moment_check(limit=12):
    near, far = [], []
    for d in range(1, limit):
        for x in range(1, limit - 2 * d + 1):
            for y in range(x + 1, limit - 2 * d + 1):
                vertices = [x, x + d, x + 2 * d, y, y + d, y + 2 * d]
                if len(set(vertices)) == 6:
                    near.append(witness(vertices, x + y + d, x + y + 2 * d))
    for m in range(1, limit + 1):
        for n in range(2 * m, 2 * limit + 1):
            for x in range(1, (m + 1) // 2):
                for y in range(x + 1, (m + 1) // 2):
                    vertices = [a for u in (x, y) for a in (u, m - u, n - u, n - m + u)]
                    if max(vertices) <= limit:
                        far.append(witness(vertices, m, n))
    for name, family in [('near', near), ('far', far)]:
        assert family
        # Keep repeated vertex sets as labelled witnesses. Compare both moments
        # at p=1/2, multiplied by 2**limit, with enumeration of all subsets.
        counts = [sum(a & w == w for w in family) for a in range(1 << limit)]
        first = sum(1 << (limit - w.bit_count()) for w in family)
        second = sum(1 << (limit - (u | w).bit_count()) for u in family for w in family)
        assert first == sum(counts)
        assert second == sum(x * x for x in counts)
        assert first * first <= second * sum(x > 0 for x in counts)
        print(name, 'witnesses:', len(family), '; scaled moments:', first, second)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: the checks use assertions.')
    path_check()
    rank_check()
    loop_rank_check()
    moment_check()
