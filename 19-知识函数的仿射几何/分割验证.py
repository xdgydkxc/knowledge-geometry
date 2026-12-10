"""以独立的真值表决策树搜索核对构造算法和二次型证书。"""
from itertools import combinations
from random import Random
from 仿射分割 import (Leaf, affine_path, parity, partition_circuit, quadratic_flat, quadratic_sandwich,
                  change_basis_product, linear_basis)
from 验证 import minimum_depth


def audit_circuit(n, gates):
    tree = partition_circuit(n, gates)
    tables = [0] * len(gates)
    depth = 0
    for x in range(1 << n):
        bits = [(x >> i) & 1 for i in range(n)] + [0, 1]
        for g, (op, i, j) in enumerate(gates):
            value = bits[i] ^ bits[j] if op == 'xor' else bits[i] & bits[j]
            bits.append(value)
            tables[g] |= value << x
        node = tree
        explicit_path = []
        while not isinstance(node, Leaf):
            value = parity(node.form & (x | (1 << n)))
            explicit_path.append((node.form, value))
            node = node.one if value else node.zero
        assert [parity(f & (x | (1 << n))) for f in node.values] == bits[n+2:]
        assert affine_path(n, gates, x) == (explicit_path, node)
        depth = max(depth, len(explicit_path))
    optimum = minimum_depth(tables, n)
    assert optimum <= depth <= 2 * optimum
    return optimum, depth


def table(n, form):
    return sum((sum(((x >> i) & (x >> j) & (form[i] >> j) & 1)
                    for i, j in combinations(range(n), 2)) % 2) << x for x in range(1 << n))


def edge_form(n, edges):
    rows = [0] * n
    for i, j in edges:
        rows[i] ^= 1 << j
        rows[j] ^= 1 << i
    return tuple(rows)


def audit_forms(n, forms):
    expected = minimum_depth([table(n, form) for form in forms], n)
    if expected:
        assert quadratic_flat(n, forms, expected - 1) is None
    certificate = quadratic_flat(n, forms, expected)
    assert certificate is not None and len(certificate) == n - expected
    lower, approximate = quadratic_sandwich(n, forms)
    assert lower <= expected <= n - len(approximate) == 2 * lower
    assert len(linear_basis(approximate)) == len(approximate)
    assert all(not any(change_basis_product(form, approximate)) for form in forms)
    assert len(linear_basis(certificate)) == len(certificate)
    assert all(not any(change_basis_product(form, certificate)) for form in forms)
    return expected


if __name__ == '__main__':
    n = 4
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        chosen = [edge for i, edge in enumerate(edges) if mask >> i & 1]
        expected = audit_forms(n, [edge_form(n, [edge]) for edge in chosen])
        cover = min(v.bit_count() for v in range(1 << n)
                    if all(((v >> i) | (v >> j)) & 1 for i, j in chosen))
        assert expected == cover
    rng = Random(62)
    for _ in range(80):
        forms = [edge_form(5, [edge for edge in combinations(range(5), 2) if rng.randrange(2)])
                 for _ in range(rng.randint(1, 4))]
        audit_forms(5, forms)
    for _ in range(120):
        gates = []
        for i in range(12):
            gates.append((rng.choice(('xor', 'and')), rng.randrange(6+i), rng.randrange(6+i)))
        audit_circuit(4, gates)
    star = [('and', 0, i) for i in range(1, 5)]
    assert audit_circuit(5, [('and', 0, 1)]) == (1, 2)
    # s=1，两组数据线 (1,2) 和 (3,4)，选择线 0。
    address = [('xor', 0, 6), ('and', 7, 1), ('and', 8, 2), ('and', 0, 3), ('and', 10, 4)]
    assert audit_circuit(5, address)[0] == 2
    print("64 graphs; 80 dense quadratic systems; 120 circuits: exact checks passed")
    print("single AND, shared-input star, one-bit address (optimum, built depth):",
          audit_circuit(5, [('and', 0, 1)]), audit_circuit(5, star), audit_circuit(5, address))
