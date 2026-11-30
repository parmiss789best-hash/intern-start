import sys
if sys.prefix != sys.base_prefix:
    print("virtual environment = active")
else:
    print("virtual environment = not active")