"""
Call Stack
fibonacci(4)
├── fibonacci(3)
│   ├── fibonacci(2)
│   │   ├── fibonacci(1) → 1 (base case)
│   │   ├── fibonacci(0) → 0 (base case)
│   │   └── fibonacci(2) = 1 + 0 → 1
│   ├── fibonacci(1) → 1 (base case)
│   └── fibonacci(3) = 2 + 1 → 3
├── fibonacci(2)
│   ├── fibonacci(1) → 1 (base case)
│   ├── fibonacci(0) → 0 (base case)
│   └── fibonacci(2) = 1 + 0 → 1
└── fibonacci(4) = 3 + 1 → 4
"""


def fibonacci(n):

    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def print_fibonacci_recursive(count):
    for i in range(count):
        print(fibonacci(i), end=" ")