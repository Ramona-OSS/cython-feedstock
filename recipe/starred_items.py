def smallest_and_largest(first, others):
    return min([first, *others]), max((*others, first))


assert __file__.endswith(('.so', '.pyd'))
assert smallest_and_largest(3, [2, 5]) == (2, 5)
assert smallest_and_largest(3, []) == (3, 3)
assert [(index, rest) for index, *rest in enumerate('ab')] == [(0, ['a']), (1, ['b'])]
assert [(key, rest) for key, *rest in {1: 2}.items()] == [(1, [2])]
