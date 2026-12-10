import tracemalloc


def read_measurements(lines: list[str]):
    """Преобразует непустые строки в вещественные числа."""
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        yield float(stripped)


def filter_range(values: list[float], minimum: float, maximum: float):
    """Пропускает только значения из закрытого диапазона [minimum, maximum]."""

    for value in values:
        if minimum <= value <= maximum:
            yield value


def moving_average(values: list[float], window_size: int):
    """Выдаёт скользящее среднее для заданного размера окна."""

    if window_size <= 0:
        raise ValueError("window_size должен быть положительным целым числом")

    window: list[float] = []
    for value in values:
        window.append(value)
        if len(window) > window_size:
            window.pop(0)
        if len(window) == window_size:
            yield sum(window) / window_size


def take(n: int, iterable):
    """Выдаёт первые n элементов iterable, затем останавливается."""
    if n <= 0:
        return
    iterator = iter(iterable)
    count = 0
    while count < n:
        try:
            yield next(iterator)
        except StopIteration:
            return
        count += 1


def drop(n: int, iterable):
    """Пропускает первые n элементов и выдаёт остаток."""
    iterator = iter(iterable)
    count = 0
    while count < n:
        try:
            next(iterator)
        except StopIteration:
            return
        count += 1
    yield from iterator


def batch(iterable, size: int):
    """Группирует элементы в кортежи по size."""
    if size <= 0:
        raise ValueError("size должен быть положительным")
    iterator = iter(iterable)
    while True:
        block = []
        for _ in range(size):
            try:
                block.append(next(iterator))
            except StopIteration:
                if block:
                    yield tuple(block)
                return
        yield tuple(block)

    
if __name__ == '__main__':
    raw_lines: list[str] = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]

    pipeline = moving_average(filter_range(read_measurements(raw_lines), 9.0, 13.0,), 3)
    first = next(pipeline)
    second = next(pipeline)
    print("Первые два элемента:", first, second)
    rest = list(pipeline)
    print("Оставшиеся:", rest) 
    

    print("\nПовторный обход:", list(pipeline))
    pipeline2 = moving_average(filter_range(read_measurements(raw_lines), 9.0, 13.0,), 3)
    print("Новый конвейер:", list(pipeline2))


    print('\nпервые 2:', list(take(2, moving_average(filter_range(read_measurements(raw_lines), 9.0, 13.0,), 3))))
    print('1 убрать:', list(drop(1, moving_average(filter_range(read_measurements(raw_lines), 9.0, 13.0,), 3))))
    for pack in batch(moving_average(filter_range(read_measurements(raw_lines), 9.0, 13.0,), 3), 2):
        print("пакет:", pack)   

    squares_even: list[int] = [x**2 for x in range(1, 21) if x % 2 == 0]
    lengths: set[int] = {len(s) for s in ["", "a", "bb", "", "ccc"] if s}
    squares_dict: dict[int, int] = {n: n**2 for n in range(1, 11)}
    total = sum(x**2 for x in range(1, 10**6 + 1))
    print()
    print(squares_even, lengths, squares_dict, total, sep='\n')


    tracemalloc.start()
    lst = [x * x for x in range(1_000_000)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print("\nвключение (байты):  пик =", peak)

    tracemalloc.start()
    total = sum(x * x for x in range(1_000_000))
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print("генератор (байты):  пик =", peak)

