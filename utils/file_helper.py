def save_list_to_file(data_list, filename):
    """Saves a list of items to a file, each on a new line."""
    try:
        with open(filename, 'w') as f:
            for item in data_list:
                f.write(f"{item}\n")
        print(f"Successfully saved {len(data_list)} items to {filename}")
    except Exception as e:
        print(f"An error occurred while saving: {e}")

def read_list_from_file(filename):
    """Reads lines from a file and returns them as a list."""
    try:
        with open(filename, 'r') as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []