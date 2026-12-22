class Base[T]:
    type Alias = DefinedLater

    def method[S: DefinedLater](self, value: S) -> S:
        return value

    DefinedLater = int


class Derived(Base[int]):
    pass


def first[T](values: list[T], default=tuple(i for i in range(3))) -> T:
    return values[0], default


assert __file__.endswith(('.so', '.pyd'))
assert Derived().method(1) == 1
assert Derived.__orig_bases__ == (Base[int],)
assert Base.Alias.__value__ is int
assert Base.method.__type_params__[0].__bound__ is int
assert first([1]) == (1, (0, 1, 2))
