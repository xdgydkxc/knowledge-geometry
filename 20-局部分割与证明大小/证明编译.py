"""特征二正式 PC。单项式为带重复变量的有序元组，零行用 None 引用。"""
from dataclasses import dataclass
from functools import lru_cache

ZERO = frozenset()
ONE = frozenset([()])


def var(i):
    return frozenset([(i,)])


def times(p, q):
    result = set()
    for m in p:
        for n in q:
            result.symmetric_difference_update([tuple(sorted(m + n))])
    return frozenset(result)


def boolean(i):
    return times(var(i), var(i)) ^ var(i)


@dataclass(frozen=True)
class Line:
    p: frozenset
    rule: str
    args: tuple


class Proof:
    def __init__(self):
        self.lines = []
        self.known = {}

    def poly(self, ref):
        return ZERO if ref is None else self.lines[ref].p

    def put(self, p, rule, *args):
        if not p:
            return None
        if p not in self.known:
            self.known[p] = len(self.lines)
            self.lines.append(Line(p, rule, args))
        return self.known[p]

    def axiom(self, p):
        return self.put(p, "axiom")

    def add(self, a, b):
        return self.put(self.poly(a) ^ self.poly(b), "add", a, b)

    def mul(self, a, i):
        return self.put(times(self.poly(a), var(i)), "mul", a, i)

    def sum(self, refs):
        level = [r for r in refs if r is not None]
        while len(level) > 1:
            level = [self.add(level[i], level[i+1]) if i+1 < len(level) else level[i]
                     for i in range(0, len(level), 2)]
        return level[0] if level else None

    def scale(self, ref, q):
        terms = []
        for m in sorted(q):
            line = ref
            for i in m:
                line = self.mul(line, i)
            terms.append(line)
        return self.sum(terms)

    def boolean_difference(self, p):
        """从布尔公理推出 p + ml(p)，正式环内的每个指数下降一步。"""
        differences = []
        for m in sorted(p):
            factors = list(m)
            j = 1
            while j < len(factors):
                if factors[j] != factors[j-1]:
                    j += 1
                    continue
                i = factors[j]
                rest = factors[:j-1] + factors[j+1:]
                differences.append(self.scale(self.axiom(boolean(i)), [tuple(rest)]))
                del factors[j]
        return self.sum(differences)

    def size(self):
        return sum(len(line.p) for line in self.lines)


def check(proof, axioms, variables, final):
    """按父行重放，仅可引用已出现行；零行由生成器略去。"""
    for k, line in enumerate(proof.lines):
        if line.rule == "axiom":
            assert line.p in axioms
        elif line.rule == "add":
            a, b = line.args
            assert a is not None and b is not None and 0 <= a < k and 0 <= b < k
            assert line.p == proof.poly(a) ^ proof.poly(b)
        elif line.rule == "mul":
            a, i = line.args
            assert a is not None and 0 <= a < k and 0 <= i < variables
            expected = frozenset(tuple(sorted(m + (i,))) for m in proof.poly(a))
            assert line.p == expected
        else:
            raise ValueError(line.rule)
        assert all(0 <= i < variables for m in line.p for i in m)
    assert proof.poly(final) == ONE


def gate_axioms(n, gates):
    """门的输入以原变量、随后各门的输出编号，-1 与 -2 表示常数 0、1。"""
    def wire(i):
        return ZERO if i == -1 else ONE if i == -2 else var(i)
    result = []
    for j, (op, a, b) in enumerate(gates):
        if op not in ("xor", "and") or not (-2 <= a < n+j and -2 <= b < n+j):
            raise ValueError("门输入或拓扑顺序无效")
        u, v = wire(a), wire(b)
        result.append(var(n+j) ^ (u ^ v if op == "xor" else times(u, v)))
    return result


def sparse_projection(n, gates):
    """每个单项式逆拓扑代回，并用集合去除重复布尔因子。"""
    gates = tuple(gates)

    @lru_cache(None)
    def project_term(m):
        current = {frozenset(m)}
        for j in reversed(range(len(gates))):
            z = n+j
            op, a, b = gates[j]
            after = set()
            for term in current:
                if z not in term:
                    after.symmetric_difference_update([term])
                    continue
                rest = term - {z}
                for factors in ([(a,), (b,)] if op == "xor" else [(a, b)]):
                    if -1 not in factors:
                        after.symmetric_difference_update([rest | (set(factors) - {-2})])
            current = after
        return frozenset(tuple(sorted(t)) for t in current)

    def project(p):
        image = ZERO
        for m in p:
            image ^= project_term(m)
        return image
    return project


def compile_sparse(n, gates, original, source, final):
    definitions = gate_axioms(n, gates)
    extended = set(original) | set(definitions) | {boolean(i) for i in range(n+len(gates))}
    check(source, extended, n+len(gates), final)
    out = Proof()
    project = sparse_projection(n, gates)
    refs = []
    for line in source.lines:
        if line.rule == "axiom":
            if line.p in original:
                r = out.add(out.axiom(line.p), out.boolean_difference(line.p))
            else:
                r = None
        elif line.rule == "add":
            a, b = line.args
            r = out.add(refs[a], refs[b])
        else:
            a, i = line.args
            raw = out.scale(refs[a], project(var(i)))
            r = out.add(raw, out.boolean_difference(out.poly(raw)))
        assert out.poly(r) == project(line.p)
        refs.append(r)
    return out, refs[final]


def mask_poly(mask, n):
    return frozenset([(i,) for i in range(n) if mask >> i & 1] + ([()] if mask >> n & 1 else []))


def local_compile(n, gates, original, source, final, queries, *, full=False):
    """queries 把内部节点路径映到全局仿射查询掩码。full=True 供全叶基线比较。"""
    from 仿射分割 import affine_product, _restrict
    const = 1 << n
    definitions = gate_axioms(n, gates)
    check(source, set(original) | set(definitions) | {boolean(i) for i in range(n+len(gates))},
          n+len(gates), final)
    guards, labels, factors = {}, {}, {}
    def visit(path, inputs, inherited, guard):
        guards[path] = guard
        current = dict(inherited)
        reduced = dict(enumerate(inputs))
        reduced[-1], reduced[-2] = 0, const
        def restrict_mask(mask):
            value = mask & const
            for i in range(n):
                if mask >> i & 1:
                    value ^= inputs[i]
            return value
        for j, (op, a, b) in enumerate(gates):
            z = n+j
            if z in current:
                reduced[z] = restrict_mask(current[z])
            elif a in reduced and b in reduced:
                u, v = reduced[a], reduced[b]
                val = u ^ v if op == "xor" else affine_product(u, v, const)
                if val is not None:
                    current[z] = reduced[z] = val
        labels[path] = current
        if path not in queries:
            if len(current) != len(gates):
                raise ValueError("分区叶未能线性化全部门")
            return
        q = queries[path]
        if not 0 <= q < 2*const or restrict_mask(q) & (const-1) == 0:
            raise ValueError("分割询问在区域上必须非常数")
        for b in (0, 1):
            child = path + (b,)
            factors[child] = mask_poly(q ^ (const if b == 0 else 0), n)
            visit(child, _restrict(inputs, restrict_mask(q), b, const), current,
                  times(guard, factors[child]))
    visit((), tuple(1 << i for i in range(n)), {}, ONE)
    if not set(queries) <= set(guards):
        raise ValueError("查询表中有不可达节点")

    def cut(needed, path=()):
        if path not in queries or (not full and needed <= labels[path].keys()):
            return [path]
        return cut(needed, path+(0,)) + cut(needed, path+(1,))

    def image(p, path):
        value = ZERO
        for monomial in p:
            term = ONE
            for i in monomial:
                factor = var(i) if i < n else mask_poly(labels[path][i], n)
                term = times(term, factor)
            value ^= term
        return times(guards[path], value)

    out = Proof()
    cache = {}
    fine_counts = []
    def fetch(line, path):
        key = (line, path)
        if key not in cache:
            cache[key] = out.scale(fetch(line, path[:-1]), factors[path])
        return cache[key]

    for i, line in enumerate(source.lines):
        needed = {j for m in line.p for j in m if j >= n}
        support = set(needed)
        if line.rule == "add":
            for parent in line.args:
                support.update(j for m in source.poly(parent) for j in m if j >= n)
        fine = {}
        for path in cut(support):
            if line.rule == "axiom":
                if line.p in original:
                    # 用边上的仿射因子逐次乘，保留每一中间行。
                    r = out.axiom(line.p)
                    for depth in range(1, len(path)+1):
                        r = out.scale(r, factors[path[:depth]])
                else:
                    r = out.boolean_difference(image(line.p, path))
            elif line.rule == "add":
                a, b = line.args
                r = out.add(fetch(a, path), fetch(b, path))
            else:
                a, j = line.args
                factor = var(j) if j < n else mask_poly(labels[path][j], n)
                r = out.scale(fetch(a, path), factor)
            assert out.poly(r) == image(line.p, path)
            fine[path] = r
        fine_counts.append(len(fine))

        def merge(path):
            if path in fine:
                return fine[path]
            return out.add(merge(path+(0,)), merge(path+(1,)))
        for path in cut(needed):
            r = merge(path)
            assert out.poly(r) == image(line.p, path)
            cache[i, path] = r
    def finish(path):
        if (final, path) in cache:
            return cache[final, path]
        return out.add(finish(path+(0,)), finish(path+(1,)))
    return out, finish(()), fine_counts
