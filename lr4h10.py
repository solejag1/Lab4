def my_reduce(func, iterable, initial=None):
    iterator = iter(iterable)

    if initial is None:
        try:
            accumulator = next(iterator)
        except StopIteration:
            raise TypeError("reduce() of empty sequence with no initial value")
    else:
        accumulator = initial

    for item in iterator:
        accumulator = func(accumulator, item)

    return accumulator

numbers = [1, 2, 3, 4, 5]

sum_result = my_reduce(lambda acc, x: acc + x, numbers)
print(f"Сумма чисел: {sum_result}")

product_result = my_reduce(lambda acc, x: acc * x, numbers)
print(f"Произведение чисел: {product_result}")

max_result = my_reduce(lambda acc, x: acc if acc > x else x, numbers)
print(f"Максимальный элемент: {max_result}")