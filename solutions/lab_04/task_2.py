class StepRange:
    """Последовательность целых чисел с произвольным ненулевым шагом."""

    start: int
    stop: int
    step: int

    def __init__(self, start: int, stop: int, step: int) -> None:
        if step == 0:
            raise ValueError('step не может быть равен нулю')
        self.start = start
        self.stop = stop
        self.step = step

    
    def __len__(self) -> int:
        if self.step > 0:
            if self.start >= self.stop:
                return 0
            n = (self.stop - self.start) // self.step
            r = (self.stop - self.start) % self.step
        else:
            if self.start <= self.stop:
                return 0
            n = (self.start - self.stop) // -self.step
            r = (self.start - self.stop) % -self.step
        return n + (1 if r else 0)
    

    def __contains__(self, x: int) -> bool:
        if self.step > 0:
            if not (self.start <= x < self.stop):
                return False
        else:
            if not (self.stop < x <= self.start):
                return False
        return (x - self.start) % self.step == 0
    

    def __repr__(self) -> str:
        return f"StepRange({self.start}, {self.stop}, {self.step})"


    def __iter__(self) -> "StepRangeIterator":
        return StepRangeIterator(self)
    

class StepRangeIterator:
    """Хранит текущее состояние обхода экземпляра класса StepRange"""

    _current: int
    _stop: int
    _step: int

    def __init__(self, step_range: StepRange) -> None:
        self._current = step_range.start
        self._stop = step_range.stop
        self._step = step_range.step


    def __iter__(self) -> "StepRangeIterator":
        return self   
    

    def __next__(self) -> int:
        if self._step > 0:
            if self._current >= self._stop:
                raise StopIteration
        else:
            if self._current <= self._stop:
                raise StopIteration
        value = self._current
        self._current += self._step
        return value
    

if __name__ == '__main__':
    numbers: StepRange = StepRange(2, 11, 3)
    print(list(numbers))

    print("\nпри нулевом шаге")
    try:
        StepRange(0, 5, 0)
    except ValueError as e:
        print("ValueError:", e)

    print('\nпроверка случаев:')
    print(list(StepRange(0, 5, 1)))
    print(list(StepRange(5, 0, -1)))
    print(list(StepRange(0, 0, 1)))
    print(list(StepRange(0, 5, -1)))

    print("\nмногократный обход")
    r: StepRange = StepRange(1, 13, 2)
    print(list(r))
    print(list(r))

    print('\nнезависимые итераторы')
    it_1: StepRangeIterator
    it_2: StepRangeIterator
    it_1, it_2 = iter(r), iter(r)
    print('it_1 element 1:', next(it_1))
    print('it_1 element 2:', next(it_1))
    print('it_2 element 1:', next(it_2))
    print('it_2 element 2:', next(it_2))
    print('it_1 element 3:', next(it_1))
    print('it_2 element 3:', next(it_2))