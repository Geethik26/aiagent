from functions.write_file import write_file
import os

# Ensure the calculator directory exists for our tests
os.makedirs("calculator", exist_ok=True)

print("--- Test 1: Overwrite existing file ---")
# We're overwriting lorem.txt from the previous lesson
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("\n")

print("--- Test 2: Create new file in subdirectory ---")
# This should automatically create the 'pkg' directory if it doesn't exist
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("\n")

print("--- Test 3: Security Check (/tmp) ---")
# This should fail because it tries to write outside the 'calculator' directory
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
