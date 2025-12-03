import os
from functions.get_file_content import get_file_content

# --- Setup: Generate the large lorem.txt file for testing ---
lorem_path = os.path.join("calculator", "lorem.txt")
# Ensure the directory exists
os.makedirs("calculator", exist_ok=True)
# Write 20,000+ characters
with open(lorem_path, "w", encoding="utf-8") as f:
    f.write("Lorem ipsum dolor sit amet. " * 2000)

# --- Run Tests ---
print("--- Test 1: Lorem Ipsum (Truncation) ---")
content = get_file_content("calculator", "lorem.txt")
# We check if the truncation message is at the end
print(f"Ends with truncation message: {content.endswith('characters]')}")
print(f"Length: {len(content)}")
print("\n")

print("--- Test 2: Read main.py ---")
print(get_file_content("calculator", "main.py"))
print("\n")

print("--- Test 3: Read pkg/calculator.py ---")
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n")

print("--- Test 4: Security Check (/bin/cat) ---")
print(get_file_content("calculator", "/bin/cat"))
print("\n")

print("--- Test 5: Missing File ---")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
