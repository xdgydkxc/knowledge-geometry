"""用完整真值表检验两种精确分割，并在较大维数上核验构造证书。"""
from functools import lru_cache
from itertools import combinations
from random import Random

from 仿射分割 import Leaf, parity
from 精确分割 import exact_parallel, exact_partition, parallel_leaf
from 验证 import minimum_depth


@lru_cache(None)
def spaces(n):
    # 从零子空间出发添加任意向量，枚举全部实际方向空间。
    subspaces = {frozenset([0])}
    for v in range(1, 1 << n):
        subspaces |= {u | {x ^ v for x in u} for u in subspaces}
    return sorted(subspaces, key=len, reverse=True)


def flat_on_cosets(table, subspace, n):
    for u, v in combinations(subspace - {0}, 2):
        for x in range(1 << n):
            if ((table >> x) ^ (table >> (x ^ u)) ^
                (table >> (x ^ v)) ^ (table >> (x ^ u ^ v))) & 1:
                return False
    return True


def brute_parallel(n, tables):
    for subspace in spaces(n):
        if all(flat_on_cosets(t, subspace, n) for t in tables):
            return n - (len(subspace).bit_length() - 1)
    raise AssertionError("未找到零空间")


def run_circuit(n, gates, x):
    wires = [x >> i & 1 for i in range(n)] + [0, 1]
    for op, i, j in gates:
        wires.append(wires[i] & wires[j] if op == "and" else wires[i] ^ wires[j])
    return wires[n+2:]


def audit(n, gates):
    outputs = [run_circuit(n, gates, x) for x in range(1 << n)]
    tables = [sum(values[j] << x for x, values in enumerate(outputs)) for j in range(len(gates))]
    adaptive = minimum_depth(tables, n)
    parallel = brute_parallel(n, tables)
    for optimum, solver in ((adaptive, exact_partition), (parallel, exact_parallel)):
        if optimum:
            assert solver(n, gates, optimum - 1) is None
    tree = exact_partition(n, gates, adaptive)
    partition = exact_parallel(n, gates, parallel)
    assert tree is not None and len(partition.normals) == parallel
    longest = 0
    for x, target in enumerate(outputs):
        node, depth = tree, 0
        while not isinstance(node, Leaf):
            node = node.one if parity(node.form & x) else node.zero
            depth += 1
        longest = max(longest, depth)
        leaf = parallel_leaf(n, gates, partition, (parity(q & x) for q in partition.normals))
        for certificate in (leaf, node):
            assert [parity(mask & (x | (1 << n))) for mask in certificate.values] == target
    assert longest == adaptive
    return adaptive, parallel


def private_address(k):
    leaves = 1 << (k - 1)
    n = 3 * leaves - 1
    gates = []

    def add(op, a, b):
        gates.append((op, a, b))
        return n + 1 + len(gates)

    def build(node, prefix):
        if node >= leaves:
            u = (leaves - 1) + 2 * (node - leaves)
            add("and", add("and", prefix, u), u + 1)
            return
        address = node - 1
        neg = add("xor", address, n + 1)
        build(2 * node, add("and", prefix, neg))
        build(2 * node + 1, add("and", prefix, address))

    build(1, n + 1)
    return n, gates


if __name__ == '__main__':
    assert audit(0, []) == (0, 0)
    assert audit(1, [('xor', 0, 2), ('and', 0, 3)]) == (0, 0)
    edges = list(combinations(range(4), 2))
    for mask in range(1 << len(edges)):
        audit(4, [('and', a, b) for i, (a, b) in enumerate(edges) if mask >> i & 1])
    rng = Random(66)
    for _ in range(120):
        gates = [(rng.choice(("xor", "and")), rng.randrange(6+i), rng.randrange(6+i))
                 for i in range(12)]
        audit(4, gates)
    for k in (1, 2):
        n, gates = private_address(k)
        adaptive, optimum = audit(n, gates)
        assert (adaptive, optimum) == (k, (1 << k) - 1)
        outputs = [run_circuit(n, gates, x) for x in range(1 << n)]
        tables = [sum(vals[j] << x for x, vals in enumerate(outputs)) for j in range(len(gates))]
        count = sum(all(flat_on_cosets(t, subspace, n) for t in tables)
                    for subspace in spaces(n) if len(subspace) == 1 << (n-optimum))
        assert count == 3**(1 << (k-1))
    n, gates = private_address(3)
    tree = exact_partition(n, gates, 3)
    assert tree is not None and exact_partition(n, gates, 2) is None
    assert exact_parallel(n, gates, 6) is None
    partition = exact_parallel(n, gates, 7)
    assert partition is not None and len(partition.normals) == 7
    leaves = [parallel_leaf(n, gates, partition, ((i >> j) & 1 for j in range(7)))
              for i in range(128)]
    for x in range(1 << n):
        target = run_circuit(n, gates, x)
        leaf = tree
        while not isinstance(leaf, Leaf):
            leaf = leaf.one if parity(leaf.form & x) else leaf.zero
        assert [parity(m & (x | (1 << n))) for m in leaf.values] == target
        address = sum(parity(q & x) << j for j, q in enumerate(partition.normals))
        assert [parity(m & (x | (1 << n))) for m in leaves[address].values] == target
    # 一个只能以稠密掩码最优切分的例子，直接比对证书，无需枚举 2^96 个输入。
    n = 96
    gates = []
    wire = 0
    for i in range(1, n):
        gates.append(("xor", wire, i))
        wire = n + 1 + len(gates)
    gates.extend([("and", wire, 0), ("and", wire, 1)])
    dense = (1 << n) - 1
    assert exact_partition(n, gates, 1).form == dense
    assert exact_parallel(n, gates, 1).normals == (dense,)
    print("96-variable circuit: both solvers recovered its unique optimal 96-bit parity")
    print("64 graphs + 120 circuits: both optima and all truth-table outputs verified")
    print("private address (L, parallel L): (1,1), (2,3), (3,7); 2048 inputs in last case")
