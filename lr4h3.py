def add_three_numbers(a, b, c):
    return a + b + c

def curried_add(a):
    def add_b(b):
        def add_c(c):
            return a + b + c
        return add_c
    return add_b

result = curried_add(2)(3)(5)
print(result)

add_2 = curried_add(2)
add_2_and_3 = add_2(3)
result = add_2_and_3(5)
print(f"2 + 3 + 5 = {result}")