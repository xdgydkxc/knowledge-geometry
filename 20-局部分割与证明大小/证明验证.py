"""直接重放生成的正式 PC 证明，并用真值表独立核对稀疏代回。"""
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '19-知识函数的仿射几何'))
from 证明编译 import (Proof, ONE, ZERO, boolean, check, compile_sparse, gate_axioms,
                   local_compile, sparse_projection, times, var)


def value(p, bits):
    return sum(all(bits[i] for i in m) for m in p) % 2


def disjoint_products(count):
    n = 2 * count
    gates = [('and', 2*i, 2*i+1) for i in range(count)]
    definitions = gate_axioms(n, gates)
    products = [times(var(a), var(b)) for _, a, b in gates]
    last = ONE
    for m in products:
        last ^= m
    original = {var(2*i) for i in range(count)} | {last}
    proof = Proof()
    terms = []
    for j, (_, a, b) in enumerate(gates):
        g = proof.axiom(definitions[j])
        # a*g + b*(a²+a) = a*z + a*b；再与 a*z 相加导出原变量积。
        reduced = proof.add(proof.mul(g, a), proof.mul(proof.axiom(boolean(a)), b))
        terms.append(proof.add(reduced, proof.mul(proof.axiom(var(a)), n+j)))
    final = proof.add(proof.sum(terms), proof.axiom(last))
    return n, gates, original, proof, final


def audit_geometry():
    n, gates, original, proof, final = disjoint_products(3)
    queries = {bits: 1 << (2*len(bits)) for k in range(3) for bits in product((0, 1), repeat=k)}
    allowed = original | {boolean(i) for i in range(n)}
    for full in (False, True):
        out, target, widths = local_compile(n, gates, original, proof, final, queries, full=full)
        check(out, allowed, n, target)
        print("full leaves" if full else "local cuts", sum(widths), len(out.lines), out.size())
    out, target = compile_sparse(n, gates, original, proof, final)
    check(out, allowed, n, target)
    print("AND-only direct simulation", len(out.lines), out.size())

    # 稠密形式和同一门重复作因子；使用辅助布尔公理和真值上等于零的门定义。
    n = 3
    gates = [('xor', 0, 1), ('and', 3, 2)]
    original = {var(2), ONE ^ times(var(2), var(0)) ^ times(var(2), var(1))}
    proof = Proof()
    z, w = var(3), var(4)
    defs = gate_axioms(n, gates)
    w_line = proof.add(proof.mul(proof.axiom(var(2)), 3), proof.axiom(defs[1]))
    w2 = proof.mul(w_line, 4)
    assert proof.add(w2, proof.axiom(boolean(4))) == w_line
    no_w = proof.add(proof.axiom(next(p for p in original if p != var(2))),
                     proof.add(proof.mul(proof.axiom(defs[0]), 2), proof.axiom(defs[1])))
    final = proof.add(w_line, no_w)
    for compiler in (lambda: local_compile(n, gates, original, proof, final, {(): 3})[:2],
                     lambda: compile_sparse(n, gates, original, proof, final)):
        out, target = compiler()
        check(out, original | {boolean(i) for i in range(n)}, n, target)


def audit_projection():
    rng = Random(71)
    for _ in range(80):
        n = 4
        gates = [(rng.choice(('xor', 'and')), rng.randrange(-2, n+j), rng.randrange(-2, n+j))
                 for j in range(9)]
        func = sparse_projection(n, gates)
        ancestors = [set() for _ in range(n)]
        for j, (op, a, b) in enumerate(gates):
            cone = {j} if op == 'xor' else set()
            for v in (a, b):
                if v >= 0:
                    cone |= ancestors[v]
            ancestors.append(cone)
        for _ in range(10):
            m = tuple(sorted(rng.randrange(n+len(gates)) for _ in range(rng.randrange(1, 8))))
            projected = func(frozenset([m]))
            assert len(projected) <= 2 ** len(set.union(*(ancestors[i] for i in m)))
            for x in product((0, 1), repeat=n):
                wires = list(x)
                for op, a, b in gates:
                    u, v = [int(i == -2) if i < 0 else wires[i] for i in (a, b)]
                    wires.append(u ^ v if op == 'xor' else u & v)
                assert value(projected, x) == all(wires[i] for i in m)
    for t in range(1, 9):
        gates = [('xor', 2*i, 2*i+1) for i in range(t)]
        m = tuple(range(2*t, 3*t))
        assert len(sparse_projection(2*t, gates)(frozenset([m]))) == 2**t
    print("800 monomials checked on all inputs; tight support examples through 8 XOR gates")


if __name__ == '__main__':
    audit_geometry()
    audit_projection()
