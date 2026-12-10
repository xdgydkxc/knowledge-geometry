"""用整数计数核对方向距离、平面重建、误差界和小空间上的最优分割。"""
from functools import lru_cache
from itertools import islice, product


def bit(table, x):
    return (table >> x) & 1


def parity(mask):
    return mask.bit_count() % 2


def plane(table, x, u, v):
    return bit(table, x) ^ bit(table, x ^ u) ^ bit(table, x ^ v) ^ bit(table, x ^ u ^ v)


def check_three_variables():
    size = 8
    affine = [sum((parity(x & mask) ^ c) << x for x in range(size))
              for mask, c in product(range(size), range(2))]
    quotient = set()
    defect_counts = {}
    for table in range(1 << size):
        normalized = [0] * size
        for x in range(1, size):
            direction = x & -x
            normalized[x] = (normalized[x ^ direction] ^ plane(table, 0, direction, x ^ direction))
        representative = sum(value << x for x, value in enumerate(normalized))
        assert table ^ representative in affine
        quotient.add(representative)
        numerators = []
        for u in range(size):
            flips = sum(bit(table, x) ^ bit(table, x ^ u) for x in range(size))
            count = sum(plane(table, x, u, v) for x, v in product(range(size), repeat=2))
            assert count == 2 * flips * (size - flips)
            numerators.append(count)
        for u, v in product(range(size), repeat=2):
            assert numerators[u ^ v] <= numerators[u] + numerators[v]
        errors = min((table ^ a).bit_count() for a in affine)
        defects = sum(numerators)
        defect_counts[representative] = defects
        # p = defects / size^3; delta = errors / size.
        assert 2 * errors * (size - errors) * size <= defects <= 4 * errors * size**2
    assert len(quotient) == 16
    representatives = (0, 1 << 3 | 1 << 7, 1 << 7)
    # 三类由代数次数区分；同一三次轨道中的每个代表给出相同分歧率。
    assert {defect_counts[t] for t in quotient if t.bit_count() % 2} == {168}
    def orbit(table):
        result = set()
        for a, b, c in product(range(1, size), repeat=3):
            if a == b or c in (a, b, a ^ b):
                continue
            images = (0, a, b, a ^ b, c, c ^ a, c ^ b, c ^ a ^ b)
            for shift in range(size):
                moved = sum(bit(table, y ^ shift) << x for x, y in enumerate(images))
                linear = sum((bit(moved, e) ^ bit(moved, 0)) * e for e in (1, 2, 4))
                correction = affine[2 * linear + bit(moved, 0)]
                result.add(moved ^ correction)
        return result

    orbits = [orbit(table) for table in representatives]
    assert [len(group) for group in orbits] == [1, 7, 8]
    assert set.union(*orbits) == quotient
    matrix = [[min(defect_counts[a ^ b] for b in group) for group in orbits]
              for a in representatives]
    assert matrix == [[0, 192, 168], [192, 0, 168], [168, 168, 0]]
    print("3-variable orbit distances (denominator 512):", matrix)
    print("3 variables: 256 functions, 16 affine-output classes; all checks passed")


def minimum_depth(tables, n):
    size = 1 << n
    characters = [sum(parity(mask & x) << x for x in range(size)) for mask in range(size)]
    space = (1 << size) - 1
    affine = characters + [space ^ c for c in characters]

    @lru_cache(None)
    def solve(cell):
        # 每个叶子上的仿射函数都能延拓为全空间上的仿射函数。
        if all(any((table ^ a) & cell == 0 for a in affine) for table in tables):
            return 0
        parts = {cell & c for c in characters if 0 < (cell & c) < cell}
        return 1 + min(max(solve(part), solve(cell ^ part)) for part in parts)

    return solve(space)


def bent_family(m):
    size = 1 << m
    for g in range(1 << size):
        yield sum((parity(u & v) ^ bit(g, v)) << (u * size + v)
                  for u, v in product(range(size), repeat=2))


def check_examples():
    for m in (2, 3):
        size = 1 << (2 * m)
        for table in bent_family(m):
            for u in range(1, size):
                flips = sum(bit(table, x) ^ bit(table, x ^ u) for x in range(size))
                assert 2 * flips == size
            if m == 2:
                assert minimum_depth((table,), 2 * m) == m
        print(f"m={m}: {1 << (1 << m)} functions with identical direction distances")
    # v1*v2*v3 only flips g(7). The selected plane lies in u=0 and v3=1.
    quadratic_example = next(bent_family(3))
    cubic_example = next(islice(bent_family(3), 128, None))
    assert plane(quadratic_example, 4, 1, 2) == 0
    assert plane(cubic_example, 4, 1, 2) == 1
    for n in range(2, 6):
        tables = [sum((bit(x, 0) & bit(x, i)) << x for x in range(1 << n))
                  for i in range(1, n)]
        assert minimum_depth(tables, n) == 1
    print("16 exact scalar depths at m=2; shared-input gate families n=2..5: depth 1")


if __name__ == "__main__":
    check_three_variables()
    check_examples()
