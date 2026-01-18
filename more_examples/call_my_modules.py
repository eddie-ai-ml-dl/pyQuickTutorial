from src.formatters import print_header
from src.math_utils import get_list_summary
from utils.file_helper import save_list_to_file
import os

def main():
    print_header("Data Analysis & Export")
    
    # 1. Create some data
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    
    # 2. Process data using src logic
    stats = get_list_summary(primes)
    
    # 3. Create a report list
    report = [
        f"Prime Numbers: {primes}",
        f"Count: {stats['count']}",
        f"Sum: {stats['sum']}",
        f"Max Prime: {stats['max']}"
    ]
    
    # 4. Use utility folder to save the report
    destination_file = "./scratch_pad/prime_report.txt"
    os.makedirs(os.path.dirname(destination_file), exist_ok=True)
    save_list_to_file(report, destination_file)
    
    print(f"Analysis complete. Check '{destination_file}' for results!")

if __name__ == "__main__":
    main()

# pip install -e .