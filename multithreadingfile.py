import threading
import time


def prime_numbers():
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

    time.sleep(10)

    print(f"Task A: Found {len(primes)} prime numbers")
    print(f"Task A: Largest prime = {primes[-1]}")


def fibonacci():
    print("Task B: Calculating Fibonacci sequence...")

    a, b = 0, 1
    sequence = []

    for _ in range(100_000):
        sequence.append(a)
        a, b = b, a + b

        if len(sequence) % 20_000 == 0:
            time.sleep(1)

    print(f"Task B: Calculated {len(sequence)} Fibonacci numbers")


t1 = threading.Thread(target=prime_numbers)
t2 = threading.Thread(target=fibonacci)

t1.start()
t2.start()

t1.join()
t2.join()
