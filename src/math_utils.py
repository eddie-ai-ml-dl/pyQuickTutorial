def calculate_average(numbers):
    """Returns the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def get_list_summary(numbers):
    """Returns a dictionary with basic stats about a list."""
    if not numbers:
        return {"min": 0, "max": 0, "count": 0}
    
    return {
        "min": min(numbers),
        "max": max(numbers),
        "count": len(numbers),
        "sum": sum(numbers)
    }