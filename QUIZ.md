# PyQuickTutorial: The Modular Challenge

### **Objective**
Build a "Sequence Filter" tool. This tests your ability to add new logic to the library and orchestrate a workflow using a main script.

---

### **Task 1: Create a New Logic Function**
Open `src/math_utils.py` and add a function that filters a list to keep only even numbers.

**Requirements:**
1. Name the function `filter_even_numbers(numbers)`.
2. Use a list comprehension to find the even numbers.
3. **Important:** Ensure the function is defined inside `math_utils.py` so it can be reused later.

> **💡 Hint:** You can use a list comprehension: `[n for n in numbers if n % 2 == 0]`

---

### **Task 2: Create the Orchestration Script**
Create a new file in the root directory named `challenge_solution.py`. (Note: We avoid starting with numbers to ensure this file could be imported if needed!)

**The Workflow:**
1. **Import** `print_header` from `src.formatters`.
2. **Import** your new `filter_even_numbers` from `src.math_utils`.
3. **Import** `save_list_to_file` from `utils.file_helper`.

**Write the logic to:**
1. Use `print_header` to display "EVEN NUMBER FILTER".
2. Create a list of numbers from 1 to 30.
3. Use your **new function** to filter that list.
4. Use the **existing** `save_list_to_file` utility to save the result to `filtered_numbers.txt`.

