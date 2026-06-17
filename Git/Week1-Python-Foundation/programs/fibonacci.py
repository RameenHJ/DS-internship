def fibonacci_generator():
    a, b = 0, 1
    while True:
        #yield the current value of a
        yield a
        # update a and b to the next number in the sequence
        a, b = b, a + b

fib_gen = fibonacci_generator()

#visualize the first 500 Fibonacci numbers
for _ in range(500):
    print(next(fib_gen))