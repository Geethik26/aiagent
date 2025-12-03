from functions.run_python_file import run_python_file

print("--- Test 1: Run main.py (Usage instructions) ---")
print(run_python_file("calculator", "main.py"))
print("\n")

print("--- Test 2: Run main.py with args (Calculation) ---")
# Note: The output might be formatted JSON
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("\n")

print("--- Test 3: Run tests.py (Unit Tests) ---")
print(run_python_file("calculator", "tests.py"))
print("\n")

print("--- Test 4: Security Check (Outside Dir) ---")
print(run_python_file("calculator", "../main.py"))
print("\n")

print("--- Test 5: Missing File ---")
print(run_python_file("calculator", "nonexistent.py"))
print("\n")

print("--- Test 6: Invalid Extension ---")
print(run_python_file("calculator", "lorem.txt"))
