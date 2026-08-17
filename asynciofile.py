import asyncio


async def prime_numbers():
    print("Task A: Finding prime numbers...")

    primes = []

    for number in range(2, 100_000):
        is_prime = True

        for divisor in range(2, int(number**0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(number)

    await asyncio.sleep(5)

    print(f"Task A: Found {len(primes)} prime numbers")
    print(f"Task A: Largest prime = {primes[-1]}")


async def fibonacci():
    print("Task B: Calculating Fibonacci sequence...")

    a, b = 0, 1
    sequence = []

    for _ in range(100_000):
        sequence.append(a)
        a, b = b, a + b

        if len(sequence) % 20_000 == 0:
            await asyncio.sleep(1)

    print(f"Task B: Calculated {len(sequence)} Fibonacci numbers")


async def matrix_calculation():
    print("Task C: Performing matrix calculation...")

    size = 150

    matrix_a = [[i + j for j in range(size)] for i in range(size)]

    matrix_b = [[i * j for j in range(size)] for i in range(size)]

    result = [
        [sum(matrix_a[i][k] * matrix_b[k][j] for k in range(size)) for j in range(size)]
        for i in range(size)
    ]

    await asyncio.sleep(4)

    print("Task C: Matrix multiplication completed")
    print("Task C: Result[0][0] =", result[0][0])


async def main():
    await asyncio.gather(prime_numbers(), fibonacci(), matrix_calculation())


asyncio.run(main())
