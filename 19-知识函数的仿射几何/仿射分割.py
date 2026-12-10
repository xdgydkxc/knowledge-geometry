"""二元域上的仿射叶分割。位 j 是变量 x_j 的系数，位 n 是常数。"""
from dataclasses import dataclass


def parity(x):
    return x.bit_count() % 2


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def linear_basis(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return tuple(pivots.values())


def combinations_of_rows(rows):
    space = [0]
    for row in rows:
        space += [a ^ row for a in space]
    return space


def change_basis_product(matrix, basis):
    """将交替型限制到 basis 张成的子空间，返回基下的行。"""
    result = []
    for vector in basis:
        functional = 0
        for i in indices(vector):
            functional ^= matrix[i]
        result.append(sum(parity(functional & b) << j for j, b in enumerate(basis)))
    return tuple(result)


def checked_forms(n, forms):
    if n < 0:
        raise ValueError("维数必须非负")
    forms = tuple(tuple(form) for form in forms)
    for form in forms:
        if len(form) != n or any(row < 0 or row >> n for row in form):
            raise ValueError("矩阵形状不匹配")
        for i, row in enumerate(form):
            if row >> i & 1 or any(not (form[j] >> i & 1) for j in indices(row)):
                raise ValueError("需要对称、对角为零的二元矩阵")
    return forms


def kernel_basis(rows, n):
    """将方程化为行最简形，依次以每个自由变量为 1 取核向量。"""
    pivots = {row.bit_length() - 1: row for row in linear_basis(rows)}
    for j in sorted(pivots):
        for k in pivots:
            if k > j and pivots[k] >> j & 1:
                pivots[k] ^= pivots[j]
    return tuple((1 << i) | sum(((row >> i) & 1) << j for j, row in pivots.items())
                 for i in range(n) if i not in pivots)


def quadratic_sandwich(n, forms):
    """返回 (已证深度下界, 可行空间基)。其余维至多为下界的两倍。"""
    forms = checked_forms(n, forms)
    ambient = tuple(1 << i for i in range(n))
    lower_bound = 0
    while True:
        form = next((form for form in forms if any(form)), None)
        if form is None:
            return lower_bound, ambient
        radical = kernel_basis(form, len(ambient))
        lower_bound += (len(ambient) - len(radical)) // 2
        forms = tuple(change_basis_product(other, radical) for other in forms)
        next_ambient = []
        for v in radical:
            lifted = 0
            for i in indices(v):
                lifted ^= ambient[i]
            next_ambient.append(lifted)
        ambient = tuple(next_ambient)


def quadratic_flat(n, forms, budget):
    """找余维至多 budget 的共同全迷向子空间。返回基；无解返回 None。"""
    if budget < 0:
        raise ValueError("预算必须非负")
    forms = checked_forms(n, forms)

    def search(forms, ambient, k):
        row_basis = next((linear_basis(form) for form in forms if any(form)), ())
        if not row_basis:
            return ambient
        r = len(row_basis) // 2
        if r > k:
            return None
        # 解的消去子在这 r+1 维内至少含一个非零向量。
        for normal in combinations_of_rows(row_basis[:r + 1])[1:]:
            pivot = (normal & -normal).bit_length() - 1
            plane = tuple((1 << i) ^ (((normal >> i) & 1) << pivot)
                          for i in range(len(ambient)) if i != pivot)
            new_ambient = tuple(ambient[i] ^ (ambient[pivot] if normal >> i & 1 else 0)
                                for i in range(len(ambient)) if i != pivot)
            restricted = tuple(change_basis_product(form, plane) for form in forms)
            answer = search(restricted, new_ambient, k - 1)
            if answer is not None:
                return answer
        return None

    return search(forms, tuple(1 << i for i in range(n)), min(n, budget))


@dataclass
class Leaf:
    # 在通往此叶的输入上有效，按门的拓扑顺序给出仿射表达式。
    values: tuple


@dataclass
class Query:
    form: int
    zero: object
    one: object


def affine_product(a, b, const):
    linear_a, linear_b = a & (const - 1), b & (const - 1)
    if not linear_a:
        return b if a else 0
    if not linear_b:
        return a if b else 0
    if linear_a == linear_b:
        return a if a == b else 0
    return None


def _prepare(n, gates):
    if n < 0:
        raise ValueError("维数必须非负")
    gates = tuple(gates)
    for i, (op, a, b) in enumerate(gates):
        if op not in ("and", "xor") or not (0 <= a < n + 2 + i and 0 <= b < n + 2 + i):
            raise ValueError("需要按拓扑顺序给出合法门")
    return gates, tuple(1 << i for i in range(n))


def _analyze(inputs, gates, const):
    wires = list(inputs) + [0, const]
    for op, i, j in gates:
        a, b = wires[i], wires[j]
        value = a ^ b if op == "xor" else affine_product(a, b, const)
        if value is None:
            return a, b
        wires.append(value)
    return Leaf(tuple(wires[len(inputs)+2:]))


def _restrict(forms, question, value, const):
    # 在 question=value 下消去一个自由变量。
    linear = question & (const - 1)
    pivot = linear & -linear
    relation = question ^ (const if value else 0)
    return tuple(form ^ relation if form & pivot else form for form in forms)


def partition_circuit(n, gates):
    """构造深度至多 2L 的树。输入线 0..n-1，随后是 0、1，再是每个门的输出。"""
    gates, inputs = _prepare(n, gates)
    const = 1 << n

    def visit(cell, pending):
        if not pending:
            pending = _analyze(cell, gates, const)
            if isinstance(pending, Leaf):
                return pending
        form, *rest = pending
        children = [visit(_restrict(cell, form, b, const), _restrict(rest, form, b, const))
                    for b in (0, 1)]
        return Query(form, *children)

    return visit(inputs, ())


def affine_path(n, gates, point):
    """按需得到一个配置的查询和值，以及叶上全部门的仿射表达式。"""
    gates, cell = _prepare(n, gates)
    const = 1 << n
    if not 0 <= point < const:
        raise ValueError("配置超出输入空间")
    path = []
    while True:
        pending = _analyze(cell, gates, const)
        if isinstance(pending, Leaf):
            return path, pending
        while pending:
            form, *rest = pending
            value = parity(form & (point | const))
            path.append((form, value))
            cell = _restrict(cell, form, value, const)
            pending = _restrict(rest, form, value, const)
