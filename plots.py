from my_code import fibonacci_sequence
import numpy as np
import matplotlib.pyplot as plt

def plot_fibonacci_spiral(N=1000, color='blue', linewidth=2):
    """
    Generates and plots a continuous Fibonacci (golden) spiral using matplotlib.

    Args:
        N (int): Number of points to plot.
        color (str): Color of the spiral line.
        linewidth (int): Width of the spiral line.
    """
    # The golden ratio (phi)
    phi = (1 + np.sqrt(5)) / 2
    
    # Generate a series of angles (theta) in radians
    # More points (larger N) create a smoother curve
    theta = np.linspace(0, 8 * np.pi, N) # Spiral goes around 4 times (8*pi)

    # Calculate the radius using the logarithmic spiral formula: r = phi^(theta / (pi/2))
    # The (pi/2) ensures a 90-degree rotation per phi increase in radius, matching the Fibonacci squares
    r = phi**(theta / (np.pi / 2))
    
    # Convert polar coordinates (r, theta) to Cartesian coordinates (x, y)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    
    # Plot the spiral
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, color=color, linewidth=linewidth)
    plt.axis('equal') # Ensures the aspect ratio is equal so the spiral looks correct
    plt.axis('off') # Hides the axes for a cleaner look
    plt.title('Continuous Fibonacci Spiral (Golden Spiral)')
    plt.show()

def plot_fibonacci(sequence: list[int]) -> None:
    """Plot Fibonacci spiral.

    :param sequence: Fibonacci sequence.
    """
    # Calculate the golden ratio
    golden_ratio = sequence[-1] / sequence[-2]

    # Generate angles for the spiral
    angles = np.linspace(0, 8 * np.pi, num=len(sequence))

    # Calculate radius for logarithmic spiral
    radius = golden_ratio ** (angles / np.pi)

    # Convert to Cartesian coordinates
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)

    # Create the plot
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, color="blue", linewidth=2)
    plt.axis("equal")
    plt.axis("off")
    plt.show()

# Run the function to display the spiral
# plot_fibonacci_spiral()


plot_fibonacci(fibonacci_sequence(20))