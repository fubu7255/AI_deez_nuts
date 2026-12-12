from functions.run_python_file import run_python_file

print(f"Running test 1: {run_python_file("calculator", "main.py")}\n==========================")
print(f"Running test 2: {run_python_file("calculator", "main.py", ["3 + 5"])}==========================")
print(f"Running test 3: {run_python_file("calculator", "tests.py")}==========================")
print(f"Running test 4: {run_python_file("calculator", "../main.py")}==========================")
print(f"Running test 5: {run_python_file("calculator", "nonexistent.py")}==========================")
print(f"Running test 6: {run_python_file("calculator", "lorem.txt")}==========================")
