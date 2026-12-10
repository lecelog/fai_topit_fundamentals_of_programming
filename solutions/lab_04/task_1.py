from task_2 import StepRange


values = [10, 20, 30]
iterator = iter(values)

print(iterator is values)
print(iter(iterator) is iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))
# print(next(iterator))


def consume(iterable) -> list:
    """Собирает элементы iterable, вручную используя iter() и next()."""
    iterator = iter(iterable)
    result = []
    while True:
        try:
            result.append(next(iterator))
        except StopIteration:
            return result
        

def my_enumerate(iterable, start=0):
    """Нумерует элементы iterable, используя iter() и next()."""
    iterator = iter(iterable)
    result = []
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            return result
        result.append((start, item))
        start += 1


def my_zip(first, second):
    """Объединяет две коллекции, используя iter() и next()."""
    it_1 = iter(first)
    it_2 = iter(second)
    result = []
    while True:
        try:
            item_1 = next(it_1)
            item_2 = next(it_2)
        except StopIteration:
            return result   
        result.append((item_1, item_2))
        

if __name__ == '__main__':
    test_list = [1, 2, 3, 4, 5]
    test_tuple = (6, 7, 8, 9, 10)
    test_string = 'Programming'
    test_range = range(30, 40)

    test_iterator = iter(test_list)
    next(test_iterator)

    print('\nПроверка функции consume на разных коллекциях')
    print('list:', consume(test_list))
    print('tuple:', consume(test_tuple))
    print('string:', consume(test_string))
    print('range:', consume(test_range))
    print('iterator:', consume(test_iterator))

    print('\nСравнение повторного обхода списка и итератора')
    another_iterator = iter(test_list)
    print('list 1:', consume(test_list))
    print('list 2:', consume(test_list))
    print('iterator 1:', consume(another_iterator))
    print('iterator 2:', consume(another_iterator))

    print('\nпроверка my_enumerate и my_zip')
    print(my_enumerate(['a', 'b', 'c', 'd', 'e']))
    print(my_enumerate('Stroke'))
    print(my_enumerate(x for x in range(5)))
    print(my_enumerate(StepRange(1, 7, 2)))

    print(my_zip(['a', 'b'], [1, 3, 5, 7]))
    print(my_zip('Stroke', 'abcd'))
    print(my_zip((x for x in range(5)), (y for y in range(7))))
    print(my_zip(StepRange(1, 7, 2), StepRange(0, 8, 2)))



