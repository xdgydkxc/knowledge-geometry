"""以确定性种子校准 K4 的最小归结宽度与 PHP(3,2) 的正式 PC 次数。"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random


def parity(x):
    return x.bit_count() % 2


def xor_sum(values):
    result = 0
    for value in values:
        result ^= value
    return result


def random_basis(n, rng):
    span = {0}
    rows = []
    while len(rows) < n:
        v = rng.randrange(1, 1 << n)
        if v not in span:
            rows.append(v)
            span |= {a ^ v for a in span}
    return rows


def width(clauses, n):
    # 正负文字分别存入两个互斥的位掩码。只在一对互补文字时接纳归结式。
    for cap in range(n + 1):
        known = {c for c in clauses if (c[0] | c[1]).bit_count() <= cap}
        queue = list(known)
        for index, (pos, neg) in enumerate(queue):
            if pos == neg == 0:
                return cap
            for other_pos, other_neg in queue[:index]:
                pivot = (pos & other_neg) | (neg & other_pos)
                if pivot.bit_count() != 1:
                    continue
                child = ((pos | other_pos) ^ pivot, (neg | other_neg) ^ pivot)
                if (child[0] | child[1]).bit_count() <= cap and child not in known:
                    queue.append(child)
                    known.add(child)
    raise ValueError("consistent clauses")


def k4(rows, shift):
    edges = list(combinations(range(4), 2))
    masks = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in range(4)]
    transformed = [xor_sum(rows[i] for i in range(6) if mask >> i & 1) for mask in masks]
    bound = min((a ^ b).bit_count() for a, b in combinations(transformed, 2))
    clauses = set()
    for v, mask in enumerate(transformed):
        charge = int(v == 0) ^ parity(masks[v] & shift)
        for bits in range(64):
            if bits & ~mask == 0 and parity(bits) != charge:
                clauses.add((mask ^ bits, bits))
    return bound, width(clauses, 6)


def insert(basis, row):
    while row:
        pivot = row.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = row
            return True
        row ^= basis[pivot]
    return False


def poly_product(p, q):
    answer = set()
    for a, b in product(p, q):
        term = tuple(sorted(a + b))
        answer.symmetric_difference_update([term])
    return answer


def php(rows, shift):
    n = len(rows)
    variables = [{(j,) for j in range(n) if row >> j & 1} for row in rows]
    for i, var in enumerate(variables):
        if shift >> i & 1:
            var.add(())
    axioms = [poly_product({()} ^ variables[2*i], {()} ^ variables[2*i+1]) for i in range(3)]
    for i, j in combinations(range(3), 2):
        for h in range(2):
            axioms.append(poly_product(variables[2*i+h], variables[2*j+h]))
    return axioms + [{(i, i), (i,)} for i in range(n)]


def pc_refutable(axioms, n, degree):
    # 按次数升序排列正式单项式。以最高项为主元，使低次主元行张成低次交空间。
    terms = [t for k in range(degree + 1) for t in combinations_with_replacement(range(n), k)]
    ids = {t: j for j, t in enumerate(terms)}
    basis = {}
    for axiom in axioms:
        if all(t in ids for t in axiom):
            insert(basis, xor_sum(1 << ids[t] for t in axiom))
    multiplied = set()
    while 0 not in basis:
        fresh = [(j, row) for j, row in basis.items() if len(terms[j]) < degree and j not in multiplied]
        if not fresh:
            return False
        for j, row in fresh:
            multiplied.add(j)
            support = [t for k, t in enumerate(terms[:j+1]) if row >> k & 1]
            for v in range(n):
                insert(basis, xor_sum(1 << ids[tuple(sorted(t + (v,)))] for t in support))
    return True


if __name__ == "__main__":
    rng = Random(45)
    identity = [1 << i for i in range(6)]
    print("K4 identity (bound, width)", k4(identity, 0))
    trials = [k4(random_basis(6, rng), rng.randrange(64)) for _ in range(24)]
    print("K4 24 affine maps (bound, width): count", sorted(Counter(trials).items()))
    assert all(b <= w for b, w in trials)
    rng = Random(47)
    maps = [(identity, 0)] + [(random_basis(6, rng), rng.randrange(64)) for _ in range(5)]
    for k, (rows, shift) in enumerate(maps):
        axioms = php(rows, shift)
        print("PHP(3,2) map", k, "minimum degree", next(d for d in range(5) if pc_refutable(axioms, 6, d)))
