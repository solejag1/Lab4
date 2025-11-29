numbers = [1, 2, 3, 4, 5, 6]

def square(x):
    return x ** 2

def increment(x):
    return x + 10

def double(x):
    return x * 2

result1 = list(map(square, numbers))
result2 = list(map(increment, result1))
result3 = list(map(double, result2))

print("Исходный список:", numbers)
print("После возведения в квадрат:", result1)
print("После прибавления 10:", result2)
print("После умножения на 2:", result3)