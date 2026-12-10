"""在显式二元 AND/XOR 电路上求全门值的最优自适应分割或最优平行分割。"""
from dataclasses import dataclass
from itertools import product

from 仿射分割 import Leaf, Query, _analyze, _prepare, _restrict, indices, parity


def _sum_selected(forms, mask):
    result = 0
    for i in indices(mask):
        result ^= forms[i]
    return result


def _on_cell(n, inputs, equations):
    """按已知线性条件在原变量中参数化该叶；空集返回 None。"""
    const = 1 << n
    for normal, value in equations:
        form = _sum_selected(inputs, normal)
        if form & (const - 1):
            inputs = _restrict(inputs, form, value, const)
        elif form != value * const:
            return None
    return inputs


def _reduce_relation(rows, selector, image):
    """消去已确定的查询组合，返回剩余的组合及其目标像。"""
    while selector:
        pivot = selector.bit_length() - 1
        if pivot not in rows:
            break
        row, target = rows[pivot]
        selector ^= row
        image ^= target
    return selector, image


def _path_subsets(address, depth):
    """完全二叉树使用堆编号，节点 1 对应选择向量中的第 0 位。"""
    choices = [(0, 0)]
    node = 1
    for level in range(depth):
        answer = (address >> (depth - 1 - level)) & 1
        bit = 1 << (node - 1)
        choices += [(mask ^ bit, side ^ answer) for mask, side in choices]
        node = 2 * node + answer
    return choices


def _complete(rows, count):
    # 取自由查询为零，按主元递增求各个掩码。
    normals = [0] * count
    for pivot in sorted(rows):
        row, image = rows[pivot]
        normals[pivot] = image ^ _sum_selected(normals, row ^ (1 << pivot))
    return normals


def _concrete_tree(n, gates, inputs, normals):
    const = 1 << n

    def build(node, cell):
        if node > len(normals):
            result = _analyze(cell, gates, const)
            if not isinstance(result, Leaf):
                raise AssertionError("求出的叶子存在非仿射门")
            return result
        normal = normals[node-1]
        form = _sum_selected(cell, normal)
        if form & (const-1) == 0:
            return build(2 * node + int(bool(form)), cell)
        return Query(normal, build(2 * node, _restrict(cell, form, 0, const)),
                     build(2 * node + 1, _restrict(cell, form, 1, const)))

    return build(1, inputs)


def _adaptive_at_depth(n, gates, inputs, depth):
    paths = [_path_subsets(i, depth) for i in range(1 << depth)]
    stack = [{}]
    const = 1 << n
    while stack:
        rows = stack.pop()
        for path in paths:
            known = []
            unknown = []
            for selector, value in path:
                remainder, target = _reduce_relation(rows, selector, 0)
                if remainder:
                    unknown.append((remainder, target))
                else:
                    known.append((target, value))
            cell = _on_cell(n, inputs, known)
            if cell is None:
                continue
            result = _analyze(cell, gates, const)
            if isinstance(result, Leaf):
                continue

            # 对首个未线性化门，任选一项加入已知关系后重新扫描。
            u, v = result
            targets = [f & (const-1) for f in (u, v, u ^ v)]
            candidates = dict.fromkeys((rem, offset ^ target)
                                       for rem, offset in unknown for target in targets)
            for rem, image in reversed(candidates):
                pivot = rem.bit_length() - 1
                stack.append({**rows, pivot: (rem, image)})
            break
        else:
            normals = _complete(rows, (1 << depth) - 1)
            return _concrete_tree(n, gates, inputs, normals)
    return None


def exact_partition(n, gates, budget):
    """返回预算内深度最小的树；若不存在则返回 None。"""
    gates, inputs = _prepare(n, gates)
    if budget < 0:
        raise ValueError("预算必须非负")
    for depth in range(min(n, budget) + 1):
        answer = _adaptive_at_depth(n, gates, inputs, depth)
        if answer is not None:
            return answer
    return None


@dataclass(frozen=True)
class ParallelPartition:
    # 全部陪集共用这些独立查询。叶标签可按给定答案用 parallel_leaf 生成。
    normals: tuple


def parallel_leaf(n, gates, partition, answers):
    gates, inputs = _prepare(n, gates)
    answers = tuple(answers)
    if len(answers) != len(partition.normals) or any(b not in (0, 1) for b in answers):
        raise ValueError("叶答案与查询不匹配")
    cell = _on_cell(n, inputs, zip(partition.normals, answers))
    if cell is None:
        raise ValueError("叶为空")
    leaf = _analyze(cell, gates, 1 << n)
    if not isinstance(leaf, Leaf):
        raise ValueError("该叶存在非仿射门")
    return leaf


def exact_parallel(n, gates, budget):
    """返回预算内最短的共享查询列表；无解返回 None。"""
    gates, inputs = _prepare(n, gates)
    if budget < 0:
        raise ValueError("预算必须非负")
    const = 1 << n
    for limit in range(min(n, budget) + 1):
        stack = [()]
        while stack:
            normals = stack.pop()
            for values in product((0, 1), repeat=len(normals)):
                cell = _on_cell(n, inputs, zip(normals, values))
                result = _analyze(cell, gates, const)
                if isinstance(result, Leaf):
                    continue
                if len(normals) < limit:
                    u, v = result
                    stack.extend(normals + (form & (const-1),) for form in (u, v, u ^ v))
                break
            else:
                return ParallelPartition(normals)
    return None
