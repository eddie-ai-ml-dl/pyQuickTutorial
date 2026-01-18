import matplotlib.pyplot as plt

def is_prime(n) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def test_is_prime():
    assert is_prime(2) == False
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(5) == True
    assert is_prime(16) == False
    assert is_prime(17) == True
    assert is_prime(18) == False
    assert is_prime(19) == True
    assert is_prime(20) == False

def is_list_prime(lst) -> list:
    return [x for x in lst if is_prime(x)]

def fibonacci(n) -> int:
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

def fibonacci_sequence(n_terms):
    """Generates a list of the first n_terms in the Fibonacci sequence."""
    a, b = 0, 1
    sequence = []
    for _ in range(n_terms):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def plot_circles(lst, center):
    """
    Plots circles centered at 'center' with radii from the list 'lst'.
    'center' must be a tuple (x, y).
    """
    fig, ax = plt.subplots()
    for radius in lst:
        if radius > 0:
            circle = plt.Circle(center, radius, fill=False, edgecolor='blue', linewidth=1)
            ax.add_patch(circle)
    ax.set_aspect('equal')
    ax.autoscale()
    plt.title(f'Circles centered at {center}')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True)
    plt.show()

def plot_fibonacci(fib_list):
    """
    Plots the Fibonacci sequence as a line plot.
    fib_list: list of Fibonacci numbers.
    """
    if not fib_list:
        print("Empty list, nothing to plot.")
        return
    plt.figure()
    plt.plot(range(len(fib_list)), fib_list, marker='o', linestyle='-')
    plt.title('Fibonacci Sequence')
    plt.xlabel('Index')
    plt.ylabel('Fibonacci Number')
    plt.grid(True)
    plt.show()



if __name__ == "__main__":
    # check_list = [2, 3, 4, 5, 16, 17, 18, 19, 20]
    # print(is_list_prime(check_list))
    # print(is_list_prime([3, 10, 11, 12, 13, 14, 15]))
    # test_is_prime()
    # print(fibonacci(10))  # Example usage of fibonacci function
    fib_list = fibonacci_sequence(10)
    print(fib_list)  # Example usage of fibonacci_sequence function
    # Example usage of plot_circles function
    # plot_circles([1, 2, 3, 4], (2, 2))
    # Example usage of plot_fibonacci function
    plot_fibonacci(fib_list)